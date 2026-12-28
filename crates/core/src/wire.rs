//! The JSON the API sends (`GET /v1/devotionals`). The backup set uses the same shape.
//! Unknown fields are ignored, so the server can add some without breaking old apps.

use serde::{Deserialize, Serialize};

#[derive(Debug, Deserialize)]
pub struct Feed {
    pub devotionals: Vec<WireDevotional>,
    pub server_time: Option<String>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct WireDevotional {
    pub date: String,
    pub title: String,
    pub series: String,
    pub author: String,
    pub key_verse: WireVerse,
    /// Markdown.
    pub body: String,
    pub blessing: String,
    pub prayer_points: Vec<String>,
    pub readings: Vec<WireReading>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct WireVerse {
    pub reference: String,
    pub translation: String,
    pub text: String,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct WireReading {
    pub book: String,
    pub chapter: u32,
}
