//! Phone logic shared by the iPhone and Android apps.

// Creates the code UniFFI needs so Swift and Kotlin can call into this crate.
uniffi::setup_scaffolding!();

/// The line of text both apps show on their first screen.
// `export` makes this function visible to Swift and Kotlin.
#[uniffi::export]
pub fn greeting() -> String {
    "Selah: pause, and dwell in the Word.".to_string()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn greeting_is_not_empty() {
        assert!(!greeting().is_empty());
    }
}
