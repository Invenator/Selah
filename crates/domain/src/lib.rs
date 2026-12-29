//! The data the server sends to phones (`GET /v1/devotionals`).
//!
//! `crates/core/src/wire.rs` reads this JSON on the phone. Field names and types must
//! match it: changing one here needs both developers.

use chrono::{DateTime, Utc};
use serde::{Deserialize, Serialize};

/// The whole reply to `GET /v1/devotionals`.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct DevotionalsResponse {
    /// Sorted by date. Empty when nothing has changed.
    pub devotionals: Vec<Devotional>,
    /// The server's clock. The phone sends it back as `updated_since` next time.
    pub server_time: DateTime<Utc>,
}

/// One day's devotional. Undated ones are never sent, so `date` is always there.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct Devotional {
    /// The day it opens, as `YYYY-MM-DD`.
    pub date: String,
    pub title: String,
    /// The line under the title, such as `God's Embassy | Daily Devotional`.
    pub series: String,
    pub author: String,
    pub key_verse: KeyVerse,
    /// Markdown.
    pub body: String,
    /// The closing blessing. Empty when the Pastor wrote none.
    pub blessing: String,
    pub prayer_points: Vec<String>,
    pub readings: Vec<Reading>,
    /// When its content last changed. Phones ignore it for now.
    pub updated_at: DateTime<Utc>,
}

/// The verse the devotional is built on, as the Pastor quotes it.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct KeyVerse {
    /// Such as `Joshua 1:1-2`.
    pub reference: String,
    /// The translation quoted, such as `NKJV`.
    pub translation: String,
    pub text: String,
}

/// A chapter to read. Only the reference: we store no other Bible text.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct Reading {
    pub book: String,
    pub chapter: u32,
}
