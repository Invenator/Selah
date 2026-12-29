//! Prints devotionals as JSON for the backup set the apps carry.

use selah_domain::{KeyVerse, Reading};
use serde::Serialize;

use crate::files::DevotionalFile;

/// The API's shape without `server_time` and `updated_at`. Those come from the database,
/// the phone doesn't need them here, and the backup set has never had them.
#[derive(Serialize)]
struct Backup<'a> {
    devotionals: Vec<Entry<'a>>,
}

#[derive(Serialize)]
struct Entry<'a> {
    date: &'a str,
    title: &'a str,
    series: &'a str,
    author: &'a str,
    key_verse: &'a KeyVerse,
    blessing: &'a str,
    prayer_points: &'a [String],
    readings: &'a [Reading],
    body: &'a str,
}

/// Dated devotionals from the day `from` onwards, or all of them, sorted by date.
/// Undated ones are left out, just as the API does.
pub fn json(files: &[DevotionalFile], from: Option<&str>) -> String {
    let mut devotionals: Vec<Entry> = files
        .iter()
        .filter_map(|file| {
            Some(Entry {
                date: file.date.as_deref()?,
                title: &file.title,
                series: &file.series,
                author: &file.author,
                key_verse: &file.key_verse,
                blessing: &file.blessing,
                prayer_points: &file.prayer_points,
                readings: &file.readings,
                body: &file.body,
            })
        })
        // Dates written this way sort correctly as text.
        .filter(|entry| from.is_none_or(|from| entry.date >= from))
        .collect();
    devotionals.sort_by_key(|entry| entry.date);
    serde_json::to_string_pretty(&Backup { devotionals }).expect("plain text and numbers")
}
