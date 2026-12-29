//! Compares the words of an original with its `.md` file, for a person to check.

use crate::files::DevotionalFile;

/// One word, and why it may be on only one side.
#[derive(Debug, Clone, PartialEq)]
struct Word {
    text: String,
    /// Set for words we leave out or add on purpose, such as a list number.
    expected: Option<&'static str>,
}

/// Words found on only one side, in one place.
#[derive(Debug, PartialEq)]
pub struct Difference {
    /// The words just before it, to help find it.
    pub after: String,
    /// In the original but not in our file.
    pub missing: String,
    /// In our file but not in the original.
    pub added: String,
}

#[derive(Debug, PartialEq)]
pub struct Comparison {
    /// For a person to look at.
    pub to_check: Vec<Difference>,
    /// Why other words differ, such as `sign-off`. Each reason is there once.
    pub expected: Vec<&'static str>,
    /// The original's lines under its readings heading. They are shortened in many ways
    /// ("2 Tim 1-2"), so a person compares them.
    pub original_readings: String,
}

/// Compares every word except the readings, which are returned as written.
/// Punctuation, bold and italic are ignored. Capitals are not: "god" is not "God".
pub fn compare(original: &str, file: &DevotionalFile) -> Comparison {
    let (theirs, original_readings) = original_words(original, file);
    let ours = file_words(file);
    let mut comparison = Comparison {
        to_check: Vec::new(),
        expected: Vec::new(),
        original_readings,
    };

    let kept = in_both(&theirs, &ours);
    let (mut a, mut b) = (0, 0);
    // One more step at the end, for what follows the last word they share.
    for (next_a, next_b) in kept.into_iter().chain([(theirs.len(), ours.len())]) {
        let missing = surprises(&theirs[a..next_a], &mut comparison.expected);
        let added = surprises(&ours[b..next_b], &mut comparison.expected);
        if !missing.is_empty() || !added.is_empty() {
            comparison.to_check.push(Difference {
                after: join(&theirs[a.saturating_sub(4)..a]),
                missing,
                added,
            });
        }
        (a, b) = (next_a + 1, next_b + 1);
    }
    comparison
}

/// The words with no reason to differ. Notes the reasons of the others.
fn surprises(words: &[Word], reasons: &mut Vec<&'static str>) -> String {
    let mut left = Vec::new();
    for word in words {
        match word.expected {
            None => left.push(word.clone()),
            Some(reason) if !reasons.contains(&reason) => reasons.push(reason),
            Some(_) => {}
        }
    }
    join(&left)
}

fn join(words: &[Word]) -> String {
    let texts: Vec<&str> = words.iter().map(|w| w.text.as_str()).collect();
    texts.join(" ")
}

/// The original's words, and its readings as written.
fn original_words(original: &str, file: &DevotionalFile) -> (Vec<Word>, String) {
    let title = plain(&file.title);
    let series = plain(&file.series);
    let mut words = Vec::new();
    let mut readings = Vec::new();
    let mut in_readings = false;
    for line in original.lines() {
        let text = plain(line);
        if let Some(rest) = readings_heading(line) {
            in_readings = true;
            readings.extend(Some(rest.trim()).filter(|rest| !rest.is_empty()));
            continue;
        }
        if in_readings {
            readings.extend(Some(line.trim()).filter(|line| !line.is_empty()));
            continue;
        }
        let reason = match text.as_str() {
            "shalom" | "pastor bod" | "shalom pastor bod" => Some("sign-off"),
            "pray" | "prayer" | "prayers" | "prayer points" => Some("heading"),
            text if text == title => Some("title"),
            text if text == series => Some("series"),
            _ => None,
        };
        add_line(&mut words, line, reason);
    }
    (words, readings.join("; "))
}

/// What follows a heading such as `READ TODAY:` on its line, if this line is one.
fn readings_heading(line: &str) -> Option<&str> {
    let line = line.trim().trim_matches('*');
    ["read today", "scripture references", "scripture readings"]
        .iter()
        .find_map(|heading| {
            let start = line.get(..heading.len())?;
            let rest = &line[heading.len()..];
            // "Read today's chapter" is a sentence, not a heading.
            let ends = rest.trim_start_matches(['*', ' ']);
            let is_heading = ends.is_empty() || ends.starts_with(':');
            (is_heading && start.eq_ignore_ascii_case(heading))
                .then(|| ends.trim_start_matches([':', '*']))
        })
}

/// The words of our file, in the order the Pastor writes them.
fn file_words(file: &DevotionalFile) -> Vec<Word> {
    let mut words = Vec::new();
    let verse = &file.key_verse;
    add_line(&mut words, &verse.text, None);
    add_line(&mut words, &verse.reference, None);
    add_line(&mut words, &verse.translation, Some("translation label"));
    for line in file.body.lines().chain(file.blessing.lines()) {
        add_line(&mut words, line, None);
    }
    for point in &file.prayer_points {
        add_line(&mut words, point, None);
    }
    words
}

/// Splits a line into words. All of them get `reason`, if there is one.
fn add_line(words: &mut Vec<Word>, line: &str, reason: Option<&'static str>) {
    let line = line.replace(['’', '‘'], "'");
    let line = line.trim_start_matches([' ', '*', '_', '#', '>']);
    // "1. " or "1) " at the start is a list number. Word doesn't store those as text.
    let digits = line.len() - line.trim_start_matches(|c: char| c.is_ascii_digit()).len();
    let after = line[digits..].trim_start_matches('\\');
    let is_numbered = digits > 0 && after.starts_with(['.', ')']);

    let mut first = true;
    // Bold and italic marks can be inside a word, so they go before splitting.
    let line = line.replace(['*', '_', '\\'], "");
    let mut rest = line.as_str();
    let in_word = |c: char| c.is_alphanumeric() || c == '\'';
    while let Some(start) = rest.find(in_word) {
        // "[26]" is a verse number copied along with the verse.
        let bracket = rest[..start].ends_with('[');
        let end = rest[start..]
            .find(|c| !in_word(c))
            .map_or(rest.len(), |length| start + length);
        let text = rest[start..end].trim_matches('\'');
        let is_number = text.chars().all(|c| c.is_ascii_digit());
        if !text.is_empty() {
            let expected = if first && is_numbered {
                Some("list number")
            } else if bracket && is_number && rest[end..].starts_with(']') {
                Some("verse number")
            } else {
                reason
            };
            words.push(Word {
                text: text.to_string(),
                expected,
            });
            first = false;
        }
        rest = &rest[end..];
    }
}

/// A line's words in small letters, for recognising headings.
fn plain(line: &str) -> String {
    let mut words = Vec::new();
    add_line(&mut words, line, None);
    join(&words).to_lowercase()
}

/// The longest run of words both sides share in the same order, as pairs of positions.
fn in_both(a: &[Word], b: &[Word]) -> Vec<(usize, usize)> {
    // longest[i][j] is how many words a[i..] and b[j..] share.
    let mut longest = vec![vec![0_u32; b.len() + 1]; a.len() + 1];
    for i in (0..a.len()).rev() {
        for j in (0..b.len()).rev() {
            longest[i][j] = if a[i].text == b[j].text {
                longest[i + 1][j + 1] + 1
            } else {
                longest[i + 1][j].max(longest[i][j + 1])
            };
        }
    }
    let mut pairs = Vec::new();
    let (mut i, mut j) = (0, 0);
    while i < a.len() && j < b.len() {
        if a[i].text == b[j].text {
            pairs.push((i, j));
            (i, j) = (i + 1, j + 1);
        } else if longest[i + 1][j] >= longest[i][j + 1] {
            i += 1;
        } else {
            j += 1;
        }
    }
    pairs
}

#[cfg(test)]
mod tests {
    use super::*;
    use selah_domain::{KeyVerse, Reading};

    const ORIGINAL: &str = "*GO FORWARD*
_Daily_

\"[1] Arise, go over\"
Joshua 1:1

Moses’ time is *over*.
1. *Fear.* Let go.

*Shalom.*
*Pastor Bod*

*PRAY*
1. Thank God;

*READ TODAY*
Joshua 1  |  Mark 4";

    fn file(body: &str) -> DevotionalFile {
        DevotionalFile {
            name: "2026-12-18.md".to_string(),
            date: Some("2026-12-18".to_string()),
            title: "GO FORWARD".to_string(),
            series: "Daily".to_string(),
            author: "Pastor Bod".to_string(),
            key_verse: KeyVerse {
                reference: "Joshua 1:1".to_string(),
                translation: "NKJV".to_string(),
                text: "Arise, go over".to_string(),
            },
            blessing: String::new(),
            prayer_points: vec!["Thank God".to_string()],
            readings: vec![Reading {
                book: "Joshua".to_string(),
                chapter: 1,
            }],
            body: body.to_string(),
        }
    }

    #[test]
    fn layout_is_expected_to_differ() {
        let found = compare(
            ORIGINAL,
            &file("Moses' time is **over**.\n\n1. **Fear.** Let go."),
        );
        assert_eq!(found.to_check, []);
        for reason in [
            "title",
            "series",
            "verse number",
            "translation label",
            "sign-off",
        ] {
            assert!(found.expected.contains(&reason), "{reason}");
        }
        assert_eq!(found.original_readings, "Joshua 1  |  Mark 4");
    }

    #[test]
    fn lists_words_that_were_lost_added_or_changed() {
        let found = compare(
            ORIGINAL,
            &file("Moses' long time is Over.\n\n1. **Fear.** go."),
        );
        let seen: Vec<_> = found
            .to_check
            .iter()
            .map(|d| (d.missing.as_str(), d.added.as_str()))
            .collect();
        assert_eq!(seen, [("", "long"), ("over", "Over"), ("Let", "")]);
        assert_eq!(found.to_check[2].after, "is over 1 Fear");
    }

    #[test]
    fn a_sentence_is_not_a_readings_heading() {
        assert_eq!(readings_heading("Read today's chapter"), None);
        assert_eq!(readings_heading("READ TODAY: Mark 4"), Some(" Mark 4"));
    }
}
