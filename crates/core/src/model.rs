//! The types the apps receive. `Record` and `Enum` make them Swift and Kotlin types too.

/// One day's devotional, ready to show.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Devotional {
    /// Written as `YYYY-MM-DD`.
    pub date: String,
    pub title: String,
    pub series: String,
    pub author: String,
    pub key_verse: KeyVerse,
    /// The reflection, already split into paragraphs and list items.
    pub body: Vec<Block>,
    pub blessing: String,
    pub prayer_points: Vec<String>,
    pub readings: Vec<Reading>,
}

#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct KeyVerse {
    pub reference: String,
    pub translation: String,
    pub text: String,
}

#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Reading {
    pub book: String,
    pub chapter: u32,
}

/// One row in the Past list.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Summary {
    pub date: String,
    pub title: String,
    pub reference: String,
}

/// One paragraph, heading or list item of the reflection.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Block {
    pub kind: BlockKind,
    pub spans: Vec<Span>,
}

#[derive(Debug, Clone, Copy, PartialEq, uniffi::Enum)]
pub enum BlockKind {
    Paragraph,
    Heading,
    Quote,
    Bullet,
    Numbered { number: u32 },
}

/// A run of text with one style.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Span {
    pub text: String,
    pub bold: bool,
    pub italic: bool,
}

#[derive(Debug, Clone, Copy, PartialEq, uniffi::Enum)]
pub enum Appearance {
    /// Follow the phone's light or dark setting.
    System,
    Light,
    Dark,
}

/// Everything the user can change. Kept on the phone between launches.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct Settings {
    /// Which of the five reading sizes is chosen, 0 (smallest) to 4.
    pub text_size: u8,
    pub appearance: Appearance,
    /// The 5:30 AM "today's devotional is ready" alert. On by default.
    pub daily_alert: bool,
    /// The user's own reminder, separate from the alert. Off until they set it.
    pub reminder: bool,
    pub reminder_hour: u8,
    pub reminder_minute: u8,
    /// True once the Welcome screen has been shown.
    pub welcomed: bool,
}

impl Default for Settings {
    fn default() -> Self {
        Self {
            text_size: 2,
            appearance: Appearance::System,
            daily_alert: true,
            reminder: false,
            reminder_hour: 6,
            reminder_minute: 30,
            welcomed: false,
        }
    }
}

#[derive(Debug, thiserror::Error, uniffi::Error)]
#[uniffi(flat_error)]
pub enum CoreError {
    #[error("storage: {0}")]
    Storage(#[from] rusqlite::Error),
    #[error("devotional data: {0}")]
    Data(#[from] serde_json::Error),
    #[error("network: {0}")]
    Network(String),
    #[error("not a YYYY-MM-DD date: {0}")]
    BadDate(String),
}
