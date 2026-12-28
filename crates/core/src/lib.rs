//! Phone logic shared by the iPhone and Android apps.
//!
//! The apps open one [`DevotionalLibrary`] and ask it for everything:
//! today's devotional, past ones, settings, alert times and syncing. They never
//! touch the database or the internet themselves.

mod alerts;
mod library;
mod markdown;
mod model;
mod wire;

pub use alerts::{AlertTime, alert_topic};
pub use library::DevotionalLibrary;
pub use model::{
    Appearance, Block, BlockKind, CoreError, Devotional, KeyVerse, Reading, Settings, Span, Summary,
};

// Creates the code UniFFI needs so Swift and Kotlin can call into this crate.
uniffi::setup_scaffolding!();

/// The line of text both starter apps show. Goes away once the Today screens replace them.
// `export` makes this function visible to Swift and Kotlin.
#[uniffi::export]
pub fn greeting() -> String {
    "Be still, and know that I am God.".to_string()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greeting_is_not_empty() {
        assert!(!greeting().is_empty());
    }
}
