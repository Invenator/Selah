//! Loads checked files into Postgres, all of them or none.

use std::collections::{HashMap, HashSet};
use std::fmt;

use tokio_postgres::types::Json;
use tokio_postgres::{Client, Transaction};

use crate::files::{DevotionalFile, title_key};

/// What a load did, as file names.
#[derive(Debug, Default, PartialEq)]
pub struct Report {
    pub added: Vec<String>,
    pub changed: Vec<String>,
    pub unchanged: usize,
    /// Old and new file name of each devotional that was given a date.
    pub renamed: Vec<(String, String)>,
    /// Rows whose file is gone. They are left alone.
    pub without_file: Vec<String>,
}

#[derive(Debug)]
pub enum LoadError {
    /// A new dated file could belong to more than one row, or the other way round.
    Unclear(Vec<String>),
    /// The database refused something, and which file was being written if there was one.
    Database(Option<String>, tokio_postgres::Error),
}

impl fmt::Display for LoadError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            Self::Unclear(messages) => write!(f, "{}", messages.join("\n")),
            Self::Database(Some(file), error) => write!(f, "{file}: {error}"),
            Self::Database(None, error) => write!(f, "{error}"),
        }
    }
}

impl std::error::Error for LoadError {
    fn source(&self) -> Option<&(dyn std::error::Error + 'static)> {
        match self {
            Self::Unclear(_) => None,
            Self::Database(_, error) => std::error::Error::source(error),
        }
    }
}

impl From<tokio_postgres::Error> for LoadError {
    fn from(error: tokio_postgres::Error) -> Self {
        Self::Database(None, error)
    }
}

/// A row that was there before this load.
struct Stored {
    title: String,
    is_dated: bool,
    /// As text, so that every digit is compared.
    updated_at: String,
}

/// Adds the file, or updates the row that has its name. The database moves `updated_at`
/// itself, and only if the content changed.
const SAVE: &str = "
    INSERT INTO devotionals (file_name, date, title, series, author, key_verse_reference,
        key_verse_translation, key_verse_text, body, blessing, prayer_points, readings)
    VALUES ($1, $2::text::date, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12)
    ON CONFLICT (file_name) DO UPDATE SET
        date = EXCLUDED.date, title = EXCLUDED.title, series = EXCLUDED.series,
        author = EXCLUDED.author, key_verse_reference = EXCLUDED.key_verse_reference,
        key_verse_translation = EXCLUDED.key_verse_translation,
        key_verse_text = EXCLUDED.key_verse_text, body = EXCLUDED.body,
        blessing = EXCLUDED.blessing, prayer_points = EXCLUDED.prayer_points,
        readings = EXCLUDED.readings
    RETURNING updated_at::text";

/// Loads every file in one transaction. On any error nothing is changed, because a
/// transaction that isn't committed is undone.
pub async fn load(db: &mut Client, files: &[DevotionalFile]) -> Result<Report, LoadError> {
    let tx = db.transaction().await?;
    // First, so a phone that syncs meanwhile waits, and can't miss what we write.
    tx.batch_execute("LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE")
        .await?;
    let mut stored = stored_rows(&tx).await?;

    let mut report = Report::default();
    for (old, new) in find_renamed(files, &stored)? {
        let rename = "UPDATE devotionals SET file_name = $2 WHERE file_name = $1";
        tx.execute(rename, &[&old, &new]).await?;
        if let Some(row) = stored.remove(&old) {
            stored.insert(new.clone(), row);
        }
        report.renamed.push((old, new));
    }

    for file in files {
        let updated_at = save(&tx, file)
            .await
            .map_err(|error| LoadError::Database(Some(file.name.clone()), error))?;
        let was_renamed = report.renamed.iter().any(|(_, new)| *new == file.name);
        match stored.remove(&file.name) {
            None => report.added.push(file.name.clone()),
            Some(_) if was_renamed => {}
            Some(row) if row.updated_at != updated_at => report.changed.push(file.name.clone()),
            Some(_) => report.unchanged += 1,
        }
    }
    tx.commit().await?;

    report.without_file = stored.into_keys().collect();
    report.without_file.sort();
    Ok(report)
}

/// Every row, by file name.
async fn stored_rows(tx: &Transaction<'_>) -> Result<HashMap<String, Stored>, LoadError> {
    let read = "SELECT file_name, title, date IS NOT NULL, updated_at::text FROM devotionals";
    let mut stored = HashMap::new();
    for row in tx.query(read, &[]).await? {
        let details = Stored {
            title: row.try_get(1)?,
            is_dated: row.try_get(2)?,
            updated_at: row.try_get(3)?,
        };
        stored.insert(row.try_get(0)?, details);
    }
    Ok(stored)
}

/// Undated devotionals that now have a date, so their file has a new name. Each new dated
/// file is matched by title to a row with no date. Returns old and new file names.
fn find_renamed(
    files: &[DevotionalFile],
    stored: &HashMap<String, Stored>,
) -> Result<Vec<(String, String)>, LoadError> {
    let in_folder: HashSet<&str> = files.iter().map(|f| f.name.as_str()).collect();
    let mut unclear = Vec::new();
    let mut renamed: Vec<(String, String)> = Vec::new();

    let new_dated = files
        .iter()
        .filter(|f| f.date.is_some() && !stored.contains_key(&f.name));
    for file in new_dated {
        let mut matches: Vec<&String> = stored
            .iter()
            // A row whose own file is still there hasn't been renamed.
            .filter(|(name, row)| !row.is_dated && !in_folder.contains(name.as_str()))
            .filter(|(_, row)| title_key(&row.title) == title_key(&file.title))
            .map(|(name, _)| name)
            .collect();
        matches.sort();
        match matches[..] {
            [] => {}
            [old] => {
                if let Some((_, other)) = renamed.iter().find(|(name, _)| name == old) {
                    unclear.push(format!(
                        "{other} and {}: both have the title of the undated {old}",
                        file.name
                    ));
                }
                renamed.push((old.clone(), file.name.clone()));
            }
            _ => {
                let names: Vec<&str> = matches.iter().map(|name| name.as_str()).collect();
                unclear.push(format!(
                    "{}: more than one undated devotional has this title: {}",
                    file.name,
                    names.join(", ")
                ));
            }
        }
    }
    if unclear.is_empty() {
        Ok(renamed)
    } else {
        Err(LoadError::Unclear(unclear))
    }
}

/// Writes one file and returns its `updated_at`.
async fn save(
    tx: &Transaction<'_>,
    file: &DevotionalFile,
) -> Result<String, tokio_postgres::Error> {
    let row = tx
        .query_one(
            SAVE,
            &[
                &file.name,
                &file.date,
                &file.title,
                &file.series,
                &file.author,
                &file.key_verse.reference,
                &file.key_verse.translation,
                &file.key_verse.text,
                &file.body,
                &file.blessing,
                &file.prayer_points,
                &Json(&file.readings),
            ],
        )
        .await?;
    row.try_get(0)
}
