//! Checks that what the server sends is what the phone reads.

use chrono::{DateTime, Utc};
use selah_domain::{Devotional, DevotionalsResponse, KeyVerse, Reading};
use serde_json::Value;

/// The agreed reply, written out by hand.
const FIXTURE: &str = include_str!("fixtures/response.json");

/// Copies of the types in `crates/core/src/wire.rs`, the phone's side.
/// If that file changes, change these too.
mod phone {
    use serde::Deserialize;

    #[derive(Deserialize)]
    pub struct Feed {
        pub devotionals: Vec<WireDevotional>,
        pub server_time: Option<String>,
    }

    #[derive(Deserialize)]
    pub struct WireDevotional {
        pub date: String,
        pub title: String,
        pub series: String,
        pub author: String,
        pub key_verse: WireVerse,
        pub body: String,
        pub blessing: String,
        pub prayer_points: Vec<String>,
        pub readings: Vec<WireReading>,
    }

    #[derive(Deserialize)]
    pub struct WireVerse {
        pub reference: String,
        pub translation: String,
        pub text: String,
    }

    #[derive(Deserialize)]
    pub struct WireReading {
        pub book: String,
        pub chapter: u32,
    }
}

fn time(text: &str) -> DateTime<Utc> {
    text.parse().unwrap()
}

fn sample() -> DevotionalsResponse {
    DevotionalsResponse {
        devotionals: vec![Devotional {
            date: "2026-12-18".into(),
            title: "IT IS TIME TO GO FORWARD".into(),
            series: "God's Embassy | Daily Devotional".into(),
            author: "Pastor Bod".into(),
            key_verse: KeyVerse {
                reference: "Joshua 1:1-2".into(),
                translation: "NKJV".into(),
                text: "Now therefore, arise, go over this Jordan".into(),
            },
            body: "The time to go forward is **now**.".into(),
            blessing: "God bless you.".into(),
            prayer_points: vec![
                "Thank God for His word".into(),
                "Ask God for strength".into(),
            ],
            readings: vec![Reading {
                book: "Genesis".into(),
                chapter: 13,
            }],
            updated_at: time("2026-12-28T20:15:00Z"),
        }],
        server_time: time("2026-12-28T20:16:02Z"),
    }
}

#[test]
fn writes_exactly_the_agreed_json() {
    // Comparing whole values also fails on a missing, extra or renamed field.
    let agreed: Value = serde_json::from_str(FIXTURE).unwrap();
    assert_eq!(serde_json::to_value(sample()).unwrap(), agreed);
}

#[test]
fn reads_the_agreed_json_back() {
    let read: DevotionalsResponse = serde_json::from_str(FIXTURE).unwrap();
    assert_eq!(read, sample());
}

#[test]
fn the_phone_can_read_it() {
    let sent = serde_json::to_string(&sample()).unwrap();
    let feed: phone::Feed = serde_json::from_str(&sent).unwrap();

    assert_eq!(feed.server_time.as_deref(), Some("2026-12-28T20:16:02Z"));
    let d = &feed.devotionals[0];
    assert_eq!(d.date, "2026-12-18");
    assert_eq!(d.title, "IT IS TIME TO GO FORWARD");
    assert_eq!(d.series, "God's Embassy | Daily Devotional");
    assert_eq!(d.author, "Pastor Bod");
    assert_eq!(d.key_verse.reference, "Joshua 1:1-2");
    assert_eq!(d.key_verse.translation, "NKJV");
    assert_eq!(
        d.key_verse.text,
        "Now therefore, arise, go over this Jordan"
    );
    assert_eq!(d.body, "The time to go forward is **now**.");
    assert_eq!(d.blessing, "God bless you.");
    assert_eq!(d.prayer_points.len(), 2);
    assert_eq!(d.readings[0].book, "Genesis");
    assert_eq!(d.readings[0].chapter, 13);
}

#[test]
fn times_are_utc_and_keep_their_fractions() {
    // The database counts in millionths of a second. Dropping them would make the
    // phone fetch a devotional again that it already has.
    let mut response = sample();
    response.server_time = time("2026-12-28T15:16:02.123456-05:00");
    let sent = serde_json::to_value(response).unwrap();
    assert_eq!(sent["server_time"], "2026-12-28T20:16:02.123456Z");
}
