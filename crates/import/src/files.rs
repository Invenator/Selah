//! Reads the devotional files and checks every one of them.

use std::collections::BTreeMap;
use std::path::Path;
use std::{fmt, fs, io};

use chrono::NaiveDate;
use selah_domain::{KeyVerse, Reading};
use serde::Deserialize;

/// One devotional file that passed every check.
#[derive(Debug, Clone, PartialEq)]
pub struct DevotionalFile {
    /// Such as `2026-12-18.md`, without the folder. The database knows each row by this.
    pub name: String,
    /// `YYYY-MM-DD`, or nothing for a file under `undated/`.
    pub date: Option<String>,
    pub title: String,
    pub series: String,
    pub author: String,
    pub key_verse: KeyVerse,
    pub blessing: String,
    pub prayer_points: Vec<String>,
    pub readings: Vec<Reading>,
    /// Markdown.
    pub body: String,
}

/// Something wrong in one file.
#[derive(Debug, Clone, PartialEq)]
pub struct Problem {
    pub file: String,
    pub message: String,
}

impl fmt::Display for Problem {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}: {}", self.file, self.message)
    }
}

/// The YAML at the top of a file. Every field is optional here, so that a file missing
/// two of them is told about both.
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Fields {
    date: Option<String>,
    title: Option<String>,
    series: Option<String>,
    author: Option<String>,
    key_verse: Option<VerseFields>,
    blessing: Option<String>,
    prayer_points: Option<Vec<String>>,
    readings: Option<Vec<ReadingFields>>,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct VerseFields {
    reference: Option<String>,
    translation: Option<String>,
    text: Option<String>,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct ReadingFields {
    book: Option<String>,
    chapter: Option<u32>,
}

/// Titles are compared without capitals or extra spaces: dated files write them in
/// capitals, and an undated one may not.
pub fn title_key(title: &str) -> String {
    let words: Vec<&str> = title.split_whitespace().collect();
    words.join(" ").to_lowercase()
}

/// Reads every devotional in `folder` and in `folder/undated`, sorted by file name.
/// If anything is wrong anywhere, returns every problem and no devotionals.
pub fn read_folder(folder: &Path) -> io::Result<Result<Vec<DevotionalFile>, Vec<Problem>>> {
    let mut files = Vec::new();
    let mut problems = Vec::new();

    let mut paths = list(folder)?;
    let undated = folder.join("undated");
    if undated.is_dir() {
        paths.extend(list(&undated)?);
    }
    for path in paths {
        let is_undated = path.parent() == Some(undated.as_path());
        let name = file_name(&path);
        // Shown with its folder, so it is easy to find.
        let shown = if is_undated {
            format!("undated/{name}")
        } else {
            name.clone()
        };
        let result = match fs::read(&path).map(String::from_utf8) {
            Ok(Ok(text)) => check(&name, is_undated, &text),
            Ok(Err(_)) => Err(vec!["is not plain text (UTF-8)".to_string()]),
            Err(error) => Err(vec![format!("could not be read: {error}")]),
        };
        match result {
            Ok(file) => files.push(file),
            Err(messages) => problems.extend(messages.into_iter().map(|message| Problem {
                file: shown.clone(),
                message,
            })),
        }
    }

    problems.extend(left_behind(&files));
    if files.is_empty() && problems.is_empty() {
        problems.push(Problem {
            file: folder.display().to_string(),
            message: "has no devotionals in it".to_string(),
        });
    }
    Ok(if problems.is_empty() {
        Ok(files)
    } else {
        Err(problems)
    })
}

/// Everything in a folder except other folders and hidden files such as `.DS_Store`.
fn list(folder: &Path) -> io::Result<Vec<std::path::PathBuf>> {
    let mut paths = Vec::new();
    for entry in fs::read_dir(folder)? {
        let path = entry?.path();
        if !path.is_dir() && !file_name(&path).starts_with('.') {
            paths.push(path);
        }
    }
    paths.sort();
    Ok(paths)
}

fn file_name(path: &Path) -> String {
    let name = path.file_name().unwrap_or_default();
    name.to_string_lossy().into_owned()
}

/// A dated and an undated file with the same title. When a devotional gets a date its file
/// is moved, so the undated one was probably left behind, and would be stored as a copy.
fn left_behind(files: &[DevotionalFile]) -> Vec<Problem> {
    let mut dated = BTreeMap::new();
    for file in files.iter().filter(|f| f.date.is_some()) {
        dated.insert(title_key(&file.title), &file.name);
    }
    let undated = files.iter().filter(|f| f.date.is_none());
    undated
        .filter_map(|file| {
            let twin = dated.get(&title_key(&file.title))?;
            Some(Problem {
                file: format!("undated/{}", file.name),
                message: format!(
                    "title: is the same as in {twin}. Remove the undated file if it now has a date"
                ),
            })
        })
        .collect()
}

/// Checks one file. `name` has no folder in it.
pub fn check(name: &str, is_undated: bool, text: &str) -> Result<DevotionalFile, Vec<String>> {
    let Some(stem) = name.strip_suffix(".md") else {
        return Err(vec!["is not a .md file".to_string()]);
    };
    // Windows ends lines differently, which phones would see as a change.
    let text = text.replace("\r\n", "\n");
    let parts = text
        .strip_prefix("---\n")
        .and_then(|rest| rest.split_once("\n---\n"));
    let Some((yaml, body)) = parts else {
        return Err(vec![
            "must start with its fields between two lines of ---".to_string(),
        ]);
    };
    let fields: Fields = serde_saphyr::from_str(yaml).map_err(|error| {
        let line = error.location().map(|at| at.line());
        // The fields start on the file's second line.
        let place = line.map_or(String::new(), |line| format!("line {}: ", line + 1));
        let message = error.without_snippet().to_string();
        // It ends with a line number of its own, which counts from the wrong line.
        let message = message.split(" at line ").next().unwrap_or_default();
        vec![format!("{place}{message}")]
    })?;

    let mut wrong = Vec::new();
    // The database knows a row by its file name, so this would replace that day's devotional.
    if is_undated && is_real_date(stem) {
        wrong.push("has a date as its name, but is under undated/".to_string());
    }
    let date = check_date(stem, is_undated, fields.date, &mut wrong);
    let verse = fields.key_verse.unwrap_or_else(|| {
        wrong.push("key_verse: is missing".to_string());
        // Its parts are not reported as well.
        let given = || Some("-".to_string());
        VerseFields {
            reference: given(),
            translation: given(),
            text: given(),
        }
    });
    let blessing = fields.blessing.unwrap_or_else(|| {
        wrong.push("blessing: is missing. Write \"\" if there is none".to_string());
        String::new()
    });
    let file = DevotionalFile {
        name: name.to_string(),
        date,
        title: filled("title", fields.title, &mut wrong),
        series: filled("series", fields.series, &mut wrong),
        author: filled("author", fields.author, &mut wrong),
        key_verse: KeyVerse {
            reference: filled("key_verse.reference", verse.reference, &mut wrong),
            translation: filled("key_verse.translation", verse.translation, &mut wrong),
            text: filled("key_verse.text", verse.text, &mut wrong),
        },
        blessing: blessing.trim().to_string(),
        prayer_points: check_prayer_points(fields.prayer_points, &mut wrong),
        readings: check_readings(fields.readings, &mut wrong),
        body: filled("body", Some(body.to_string()), &mut wrong),
    };
    if wrong.is_empty() {
        Ok(file)
    } else {
        Err(wrong)
    }
}

/// The text of a field that must be there and hold something.
fn filled(field: &str, value: Option<String>, wrong: &mut Vec<String>) -> String {
    match value {
        None => wrong.push(format!("{field}: is missing")),
        Some(text) if text.trim().is_empty() => wrong.push(format!("{field}: is empty")),
        Some(text) => return text.trim().to_string(),
    }
    String::new()
}

fn check_date(
    stem: &str,
    is_undated: bool,
    date: Option<String>,
    wrong: &mut Vec<String>,
) -> Option<String> {
    match (&date, is_undated) {
        (Some(_), true) => {
            wrong.push("date: must not be there in a file under undated/".to_string());
        }
        (None, false) => wrong.push("date: is missing".to_string()),
        (Some(date), false) if !is_real_date(date) => {
            wrong.push(format!("date: {date} is not a date such as 2026-12-18"));
        }
        (Some(date), false) if date != stem => {
            wrong.push(format!("date: {date} does not match the file name"));
        }
        _ => {}
    }
    date
}

/// Whether this is a date written as `YYYY-MM-DD`.
pub fn is_real_date(text: &str) -> bool {
    // Written back and compared, because 2026-1-5 would be read too.
    NaiveDate::parse_from_str(text, "%Y-%m-%d").is_ok_and(|date| date.to_string() == text)
}

fn check_prayer_points(points: Option<Vec<String>>, wrong: &mut Vec<String>) -> Vec<String> {
    let Some(points) = points else {
        wrong.push("prayer_points: is missing".to_string());
        return Vec::new();
    };
    if points.is_empty() {
        wrong.push("prayer_points: is empty".to_string());
    }
    let numbered = (1..).zip(points);
    numbered
        .map(|(n, point)| filled(&format!("prayer_points, number {n}"), Some(point), wrong))
        .collect()
}

fn check_readings(readings: Option<Vec<ReadingFields>>, wrong: &mut Vec<String>) -> Vec<Reading> {
    let Some(readings) = readings else {
        wrong.push("readings: is missing".to_string());
        return Vec::new();
    };
    if readings.is_empty() {
        wrong.push("readings: is empty".to_string());
    }
    let mut checked = Vec::new();
    for (n, reading) in (1..).zip(readings) {
        let book = filled(&format!("readings, number {n}, book"), reading.book, wrong);
        let chapter = reading.chapter.unwrap_or(0);
        if chapter == 0 {
            wrong.push(format!("readings, number {n}, chapter: must be 1 or more"));
        }
        checked.push(Reading { book, chapter });
    }
    checked
}

#[cfg(test)]
mod tests {
    use super::*;

    const GOOD: &str = "---
date: 2026-12-18
title: GO FORWARD
series: Daily
author: Pastor Bod
key_verse:
  reference: Joshua 1:1-2
  translation: NKJV
  text: |-
    Arise
blessing: \"\"
prayer_points:
  - Pray
readings:
  - { book: Joshua, chapter: 1 }
---

First.

Second.
";

    fn problems(text: &str) -> Vec<String> {
        check("2026-12-18.md", false, text).unwrap_err()
    }

    #[test]
    fn reads_a_good_file() {
        let file = check("2026-12-18.md", false, GOOD).unwrap();
        assert_eq!(file.date.as_deref(), Some("2026-12-18"));
        assert_eq!(file.key_verse.text, "Arise");
        assert_eq!(file.readings[0].chapter, 1);
        assert_eq!(file.body, "First.\n\nSecond.");
        let windows = GOOD.replace('\n', "\r\n");
        assert_eq!(check("2026-12-18.md", false, &windows), Ok(file));
    }

    #[test]
    fn names_every_missing_field() {
        let text = GOOD
            .replace("author: Pastor Bod\n", "")
            .replace("  translation: NKJV\n", "")
            .replace("First.\n\nSecond.\n", "");
        assert_eq!(
            problems(&text),
            [
                "author: is missing",
                "key_verse.translation: is missing",
                "body: is empty"
            ]
        );
    }

    #[test]
    fn names_a_misspelt_repeated_or_wrong_field() {
        let misspelt = problems(&GOOD.replace("series:", "serries:"));
        assert!(misspelt[0].contains("serries"), "{misspelt:?}");
        let repeated = problems(&GOOD.replace("series: Daily", "title: Again"));
        assert!(repeated[0].contains("title"), "{repeated:?}");
        let wrong = problems(&GOOD.replace("chapter: 1", "chapter: one"));
        assert!(wrong[0].starts_with("line 15: "), "{wrong:?}");
        assert_eq!(wrong[0].matches("line").count(), 1, "{wrong:?}");
    }

    #[test]
    fn the_date_must_be_real_and_match_the_name() {
        for date in ["2026-12-19", "2026-02-30", "18 December"] {
            let found = problems(&GOOD.replace("2026-12-18", date));
            assert!(found[0].starts_with(&format!("date: {date}")), "{found:?}");
        }
        assert!(check("go-forward.md", true, GOOD).unwrap_err()[0].starts_with("date:"));
        let undated = GOOD.replace("date: 2026-12-18\n", "");
        assert_eq!(problems(&undated), ["date: is missing"]);
        assert_eq!(check("go.md", true, &undated).unwrap().date, None);
        // It would be saved over that day's devotional.
        assert_eq!(
            check("2026-12-18.md", true, &undated).unwrap_err(),
            ["has a date as its name, but is under undated/"]
        );
    }

    #[test]
    fn empty_lists_are_named() {
        let text = GOOD
            .replace("prayer_points:\n  - Pray", "prayer_points: []")
            .replace(
                "readings:\n  - { book: Joshua, chapter: 1 }",
                "readings: []",
            );
        let expected = ["prayer_points: is empty", "readings: is empty"];
        assert_eq!(problems(&text), expected);
    }

    #[test]
    fn every_devotional_in_the_repo_is_good() {
        let folder = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../content/devotionals");
        let files = read_folder(&folder).unwrap().unwrap();
        assert!(files.iter().any(|f| f.date.is_none()));
    }

    #[test]
    fn an_undated_file_left_behind_is_a_problem() {
        let dated = check("2026-12-18.md", false, GOOD).unwrap();
        let mut undated = dated.clone();
        undated.name = "go-forward.md".to_string();
        undated.date = None;
        undated.title = "Go  forward".to_string();
        let found = left_behind(&[dated, undated]);
        assert_eq!(found.len(), 1);
        assert_eq!(found[0].file, "undated/go-forward.md");
        assert!(found[0].message.contains("2026-12-18.md"));
    }
}
