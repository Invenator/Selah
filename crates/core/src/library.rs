//! The phone's saved devotionals and settings, kept in SQLite.

use std::path::Path;
use std::sync::{Arc, Mutex, MutexGuard};
use std::time::Duration;

use rusqlite::{Connection, OptionalExtension, params};

use crate::alerts::{ALERT_HOUR, ALERT_MINUTE, AlertTime, is_past_alert};
use crate::markdown;
use crate::model::{Appearance, CoreError, Devotional, KeyVerse, Reading, Settings, Summary};
use crate::wire::{Feed, WireDevotional};

/// Devotionals built into the app, so the demo works before the server is live.
/// Anything the server sends for the same date replaces them.
const BACKUP_SET: &str = include_str!("../seed/devotionals.json");

/// The biggest reply a sync accepts: far more than years of devotionals.
const MAX_REPLY_BYTES: u64 = 20 * 1024 * 1024;

type Result<T> = std::result::Result<T, CoreError>;

/// Open one of these when the app starts and keep it.
// `Object` means Swift and Kotlin hold a reference to it instead of a copy.
#[derive(uniffi::Object)]
pub struct DevotionalLibrary {
    // `Mutex` lets only one thread use the database at a time.
    db: Mutex<Connection>,
}

#[uniffi::export]
impl DevotionalLibrary {
    /// Opens (or creates) the database in `folder` and loads the backup set.
    #[uniffi::constructor]
    pub fn open(folder: String) -> Result<Arc<Self>> {
        let db = Connection::open(Path::new(&folder).join("selah.db"))?;
        // Both the app and a background alert may have it open; wait instead of failing.
        db.busy_timeout(Duration::from_secs(5))?;
        db.execute_batch(
            "CREATE TABLE IF NOT EXISTS devotionals (
                 date TEXT PRIMARY KEY,
                 json TEXT NOT NULL,
                 from_server INTEGER NOT NULL
             );
             CREATE TABLE IF NOT EXISTS kv (key TEXT PRIMARY KEY, value TEXT NOT NULL);",
        )?;
        let library = Self { db: Mutex::new(db) };
        let backup: Feed = serde_json::from_str(BACKUP_SET)?;
        library.save(&backup.devotionals, false)?;
        Ok(Arc::new(library))
    }

    /// The devotional for `today`, the user's own date as `YYYY-MM-DD`.
    /// Pass the new date after midnight and the new devotional comes back.
    pub fn today(&self, today: String) -> Result<Option<Devotional>> {
        self.devotional(today.clone(), today)
    }

    /// The devotional for `date`, or nothing if it isn't saved or hasn't opened yet.
    pub fn devotional(&self, date: String, today: String) -> Result<Option<Devotional>> {
        check_date(&date)?;
        // Dates written as YYYY-MM-DD sort correctly as plain text.
        if date > self.opened_until(&today)? {
            return Ok(None);
        }
        let json: Option<String> = self
            .db()
            .query_row(
                "SELECT json FROM devotionals WHERE date = ?1",
                [&date],
                |row| row.get(0),
            )
            .optional()?;
        Ok(match json {
            Some(json) => Some(to_devotional(serde_json::from_str(&json)?)),
            None => None,
        })
    }

    /// The text people receive when someone shares this devotional.
    pub fn share_text(&self, date: String, today: String) -> Result<Option<String>> {
        Ok(self.devotional(date, today)?.map(|d| {
            let verse = &d.key_verse;
            format!(
                "\u{201c}{}\u{201d}\n{} ({})\n\n{}\n{}\n\nShared from Selah, the daily devotional app from God's Embassy",
                verse.text, verse.reference, verse.translation, d.title, d.author
            )
        }))
    }

    /// Every devotional that has opened, newest first. Never mentions later ones.
    pub fn past(&self, today: String) -> Result<Vec<Summary>> {
        let opened = self.opened_until(&today)?;
        let db = self.db();
        let mut query =
            db.prepare("SELECT json FROM devotionals WHERE date <= ?1 ORDER BY date DESC")?;
        let rows = query.query_map([&opened], |row| row.get::<_, String>(0))?;
        let mut out = Vec::new();
        for json in rows {
            let d: WireDevotional = serde_json::from_str(&json?)?;
            out.push(Summary {
                date: d.date,
                title: d.title,
                reference: d.key_verse.reference,
            });
        }
        Ok(out)
    }

    /// The next daily alerts for an iPhone to schedule, one per saved devotional.
    /// Pass the phone's local date and time. Empty when the alert is switched off.
    pub fn next_alerts(
        &self,
        today: String,
        hour: u8,
        minute: u8,
        limit: u32,
    ) -> Result<Vec<AlertTime>> {
        check_date(&today)?;
        if !self.settings()?.daily_alert {
            return Ok(Vec::new());
        }
        // After 5:30 AM today's alert has gone, so start from tomorrow.
        let include_today = !is_past_alert(hour, minute);
        let db = self.db();
        let mut query = db.prepare(
            "SELECT date FROM devotionals WHERE date > ?1 OR (date = ?1 AND ?2)
             ORDER BY date LIMIT ?3",
        )?;
        let rows = query.query_map(params![today, include_today, limit], |row| {
            Ok(AlertTime {
                date: row.get(0)?,
                hour: ALERT_HOUR,
                minute: ALERT_MINUTE,
            })
        })?;
        Ok(rows.collect::<std::result::Result<_, _>>()?)
    }

    /// Android: decides whether an alert that just arrived should be shown, and
    /// remembers it so the same day never alerts twice. `demo` skips that memory.
    pub fn accept_alert(&self, date: String, today: String, demo: bool) -> Result<bool> {
        check_date(&date)?;
        if date != today || !self.settings()?.daily_alert {
            return Ok(false);
        }
        if demo {
            return Ok(true);
        }
        if self.get("last_alert")?.as_deref() == Some(date.as_str()) {
            return Ok(false);
        }
        self.set("last_alert", &date)?;
        Ok(true)
    }

    pub fn settings(&self) -> Result<Settings> {
        let d = Settings::default();
        Ok(Settings {
            text_size: self.number("text_size", d.text_size)?.min(4),
            appearance: match self.get("appearance")?.as_deref() {
                Some("light") => Appearance::Light,
                Some("dark") => Appearance::Dark,
                _ => Appearance::System,
            },
            daily_alert: self.number("daily_alert", d.daily_alert.into())? != 0,
            reminder: self.number("reminder", d.reminder.into())? != 0,
            reminder_hour: self.number("reminder_hour", d.reminder_hour)?.min(23),
            reminder_minute: self.number("reminder_minute", d.reminder_minute)?.min(59),
            welcomed: self.number("welcomed", d.welcomed.into())? != 0,
        })
    }

    pub fn save_settings(&self, settings: Settings) -> Result<()> {
        let appearance = match settings.appearance {
            Appearance::System => "system",
            Appearance::Light => "light",
            Appearance::Dark => "dark",
        };
        self.set("appearance", appearance)?;
        for (key, value) in [
            ("text_size", settings.text_size),
            ("daily_alert", settings.daily_alert.into()),
            ("reminder", settings.reminder.into()),
            ("reminder_hour", settings.reminder_hour),
            ("reminder_minute", settings.reminder_minute),
            ("welcomed", settings.welcomed.into()),
        ] {
            self.set(key, &value.to_string())?;
        }
        Ok(())
    }

    /// Fetches new and changed devotionals from the API and saves them.
    /// Returns how many arrived. Slow: call it away from the main thread.
    pub fn sync(&self, api_url: String) -> Result<u32> {
        let base = api_url.trim_end_matches('/');
        let agent: ureq::Agent = ureq::Agent::config_builder()
            .timeout_global(Some(Duration::from_secs(20)))
            .build()
            .into();
        let mut request = agent.get(format!("{base}/v1/devotionals"));
        // A change of server address means starting again from the beginning.
        let same_server = self.get("api_url")?.as_deref() == Some(base);
        if let Some(since) = self.get("server_time")?.filter(|_| same_server) {
            request = request.query("updated_since", since);
        }
        // The database is free while we wait for the network.
        let reply = request
            .call()
            .map_err(network)?
            .body_mut()
            .with_config()
            .limit(MAX_REPLY_BYTES)
            .read_to_string()
            .map_err(network)?;
        self.store_reply(base, &reply)
    }
}

// Helpers the apps don't see.
impl DevotionalLibrary {
    fn db(&self) -> MutexGuard<'_, Connection> {
        // If another thread crashed mid-read, the database itself is still fine to use.
        self.db.lock().unwrap_or_else(|e| e.into_inner())
    }

    /// The newest date that has opened on this phone. Usually today. After flying
    /// west it can be tomorrow's date, because what has opened stays open.
    fn opened_until(&self, today: &str) -> Result<String> {
        check_date(today)?;
        // Time zones are at most about a day apart. A bigger jump means the phone's
        // clock was wrong, and that must not open later devotionals for good.
        let furthest: String =
            self.db()
                .query_row("SELECT date(?1, '+1 day')", [today], |row| row.get(0))?;
        match self.get("opened_until")? {
            Some(saved) if saved.as_str() >= today && saved <= furthest => Ok(saved),
            _ => {
                self.set("opened_until", today)?;
                Ok(today.to_string())
            }
        }
    }

    fn store_reply(&self, base: &str, reply: &str) -> Result<u32> {
        let feed: Feed = serde_json::from_str(reply)?;
        self.save(&feed.devotionals, true)?;
        if let Some(time) = &feed.server_time {
            self.set("server_time", time)?;
            self.set("api_url", base)?;
        }
        Ok(feed.devotionals.len() as u32)
    }

    /// Saves all of them or, if anything goes wrong, none.
    fn save(&self, devotionals: &[WireDevotional], from_server: bool) -> Result<()> {
        let mut db = self.db();
        let saving = db.transaction()?;
        for d in devotionals {
            check_date(&d.date)?;
            // The backup set never replaces what the server sent.
            saving.execute(
                "INSERT INTO devotionals (date, json, from_server) VALUES (?1, ?2, ?3)
                 ON CONFLICT (date) DO UPDATE SET json = ?2, from_server = ?3
                 WHERE ?3 OR NOT from_server",
                params![d.date, serde_json::to_string(d)?, from_server],
            )?;
        }
        saving.commit()?;
        Ok(())
    }

    fn get(&self, key: &str) -> Result<Option<String>> {
        Ok(self
            .db()
            .query_row("SELECT value FROM kv WHERE key = ?1", [key], |r| r.get(0))
            .optional()?)
    }

    fn set(&self, key: &str, value: &str) -> Result<()> {
        self.db().execute(
            "INSERT INTO kv (key, value) VALUES (?1, ?2)
             ON CONFLICT (key) DO UPDATE SET value = ?2",
            [key, value],
        )?;
        Ok(())
    }

    fn number(&self, key: &str, default: u8) -> Result<u8> {
        Ok(self
            .get(key)?
            .and_then(|v| v.parse().ok())
            .unwrap_or(default))
    }
}

fn to_devotional(d: WireDevotional) -> Devotional {
    Devotional {
        date: d.date,
        title: d.title,
        series: d.series,
        author: d.author,
        key_verse: KeyVerse {
            reference: d.key_verse.reference,
            translation: d.key_verse.translation,
            text: d.key_verse.text,
        },
        body: markdown::blocks(&d.body),
        blessing: d.blessing,
        prayer_points: d.prayer_points,
        readings: d
            .readings
            .into_iter()
            .map(|r| Reading {
                book: r.book,
                chapter: r.chapter,
            })
            .collect(),
    }
}

/// Dates must look like 2026-12-18, or comparing them as text would go wrong.
fn check_date(date: &str) -> Result<()> {
    let ok = date.len() == 10
        && date.bytes().enumerate().all(|(i, c)| match i {
            4 | 7 => c == b'-',
            _ => c.is_ascii_digit(),
        });
    if ok {
        Ok(())
    } else {
        Err(CoreError::BadDate(date.to_string()))
    }
}

fn network(error: ureq::Error) -> CoreError {
    CoreError::Network(error.to_string())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn open(dir: &tempfile::TempDir) -> Arc<DevotionalLibrary> {
        DevotionalLibrary::open(dir.path().to_str().unwrap().to_string()).unwrap()
    }

    fn reply(dates: &[&str], title: &str) -> String {
        let list: Vec<_> = dates
            .iter()
            .map(|date| {
                serde_json::json!({
                    "date": date, "title": title, "series": "", "author": "Pastor Bod",
                    "key_verse": {"reference": "John 1:1", "translation": "KJV", "text": "In"},
                    "body": "Hi **you**", "blessing": "", "prayer_points": ["Pray"],
                    "readings": [{"book": "John", "chapter": 1}],
                    "updated_at": "2026-12-28T01:00:00Z"
                })
            })
            .collect();
        serde_json::json!({"devotionals": list, "server_time": "2026-12-28T01:00:00Z"}).to_string()
    }

    #[test]
    fn backup_set_opens_offline() {
        let dir = tempfile::tempdir().unwrap();
        let d = open(&dir).today("2026-12-18".into()).unwrap().unwrap();
        assert_eq!(d.title, "IT IS TIME TO GO FORWARD");
        assert_eq!(d.prayer_points.len(), 5);
        assert!(d.body.len() > 5);
    }

    #[test]
    fn backup_set_has_each_day_so_far() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        for day in [18, 21, 22, 23, 24, 28, 29] {
            let date = format!("2026-12-{day}");
            assert!(
                lib.today(date.clone()).unwrap().is_some(),
                "{date} is missing"
            );
        }
    }

    #[test]
    fn new_devotional_appears_at_midnight_and_not_before() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        lib.store_reply("x", &reply(&["2027-02-01", "2027-02-02"], "New"))
            .unwrap();
        let on = |today: &str| lib.today(today.into()).unwrap().unwrap().date;
        assert_eq!(on("2027-02-01"), "2027-02-01");
        // On the 1st, nothing hints that the 2nd is saved.
        let early = lib.devotional("2027-02-02".into(), "2027-02-01".into());
        assert!(early.unwrap().is_none());
        let past = lib.past("2027-02-01".into()).unwrap();
        assert_eq!(past[0].date, "2027-02-01");
        assert!(past.iter().all(|p| p.date.as_str() <= "2027-02-01"));
        // Midnight passes.
        assert_eq!(on("2027-02-02"), "2027-02-02");
    }

    #[test]
    fn an_opened_devotional_stays_open_after_flying_west() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        lib.store_reply(
            "x",
            &reply(&["2027-01-31", "2027-02-01", "2027-02-02"], "A"),
        )
        .unwrap();
        let newest = |today: &str| lib.past(today.into()).unwrap()[0].date.clone();
        assert_eq!(newest("2027-01-31"), "2027-01-31");
        assert_eq!(newest("2027-02-01"), "2027-02-01");
        // Landed where it is still January 31.
        assert_eq!(newest("2027-01-31"), "2027-02-01");
        // Today still follows the phone's date.
        let today = lib.today("2027-01-31".into()).unwrap().unwrap();
        assert_eq!(today.date, "2027-01-31");
    }

    #[test]
    fn a_wrong_clock_does_not_open_later_days_for_good() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        lib.store_reply("x", &reply(&["2027-02-01", "2027-03-01"], "A"))
            .unwrap();
        lib.past("2027-04-01".into()).unwrap();
        assert_eq!(lib.past("2027-02-01".into()).unwrap()[0].date, "2027-02-01");
    }

    #[test]
    fn share_text_holds_the_verse_and_hides_later_days() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        let share = |today: &str| lib.share_text("2026-12-18".into(), today.into()).unwrap();
        assert!(share("2026-12-17").is_none());
        let text = share("2026-12-18").unwrap();
        assert!(text.contains("Joshua 1:1-2 (NKJV)"));
        assert!(text.contains("IT IS TIME TO GO FORWARD"));
    }

    #[test]
    fn server_text_wins_over_the_backup_set() {
        let dir = tempfile::tempdir().unwrap();
        let title =
            |lib: &DevotionalLibrary| lib.today("2026-12-18".into()).unwrap().unwrap().title;
        let lib = open(&dir);
        lib.store_reply("x", &reply(&["2026-12-18"], "From server"))
            .unwrap();
        assert_eq!(title(&lib), "From server");
        // Opening the app again loads the backup set, which must not undo that.
        drop(lib);
        assert_eq!(title(&open(&dir)), "From server");
    }

    #[test]
    fn alerts_skip_the_past_and_days_without_a_devotional() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        lib.store_reply(
            "x",
            &reply(&["2027-02-01", "2027-02-02", "2027-02-04"], "A"),
        )
        .unwrap();
        let dates = |hour, minute| -> Vec<String> {
            lib.next_alerts("2027-02-01".into(), hour, minute, 30)
                .unwrap()
                .into_iter()
                .map(|a| a.date)
                .collect()
        };
        assert_eq!(dates(5, 29), ["2027-02-01", "2027-02-02", "2027-02-04"]);
        assert_eq!(dates(5, 30), ["2027-02-02", "2027-02-04"]);
        let mut s = lib.settings().unwrap();
        s.daily_alert = false;
        lib.save_settings(s).unwrap();
        assert!(dates(5, 0).is_empty());
    }

    #[test]
    fn android_alert_shows_once_and_only_for_today() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        let ask = |date: &str, demo| {
            lib.accept_alert(date.into(), "2026-12-28".into(), demo)
                .unwrap()
        };
        assert!(!ask("2026-12-27", false));
        assert!(ask("2026-12-28", true));
        assert!(ask("2026-12-28", false));
        assert!(!ask("2026-12-28", false));
        assert!(ask("2026-12-28", true));
    }

    #[test]
    fn settings_are_kept() {
        let dir = tempfile::tempdir().unwrap();
        assert_eq!(open(&dir).settings().unwrap(), Settings::default());
        let mine = Settings {
            text_size: 4,
            appearance: Appearance::Dark,
            daily_alert: false,
            reminder: true,
            reminder_hour: 21,
            reminder_minute: 5,
            welcomed: true,
        };
        open(&dir).save_settings(mine.clone()).unwrap();
        assert_eq!(open(&dir).settings().unwrap(), mine);
    }

    #[test]
    fn a_bad_reply_changes_nothing() {
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        assert!(lib.store_reply("x", "<html>").is_err());
        assert!(
            lib.store_reply("x", &reply(&["2027-02-01", "tomorrow"], "A"))
                .is_err()
        );
        assert!(lib.today("2027-02-01".into()).unwrap().is_none());
    }

    #[test]
    fn sync_asks_only_for_changes_the_second_time() {
        use std::io::{Read, Write};
        let server = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
        let url = format!("http://{}/", server.local_addr().unwrap());
        let asked = std::thread::spawn(move || {
            let mut asked = Vec::new();
            for body in [reply(&["2027-02-01"], "Synced"), reply(&[], "")] {
                let (mut stream, _) = server.accept().unwrap();
                let mut buf = [0u8; 4096];
                let n = stream.read(&mut buf).unwrap();
                let text = String::from_utf8_lossy(&buf[..n]).to_string();
                asked.push(text.lines().next().unwrap().to_string());
                let head = format!(
                    "HTTP/1.1 200 OK\r\nContent-Length: {}\r\nConnection: close\r\n\r\n",
                    body.len()
                );
                stream.write_all((head + &body).as_bytes()).unwrap();
            }
            asked
        });
        let dir = tempfile::tempdir().unwrap();
        let lib = open(&dir);
        assert_eq!(lib.sync(url.clone()).unwrap(), 1);
        assert_eq!(lib.sync(url).unwrap(), 0);
        let asked = asked.join().unwrap();
        assert!(asked[0].starts_with("GET /v1/devotionals HTTP"));
        assert!(asked[1].contains("updated_since=2026-12-28T01"));
        assert_eq!(
            lib.today("2027-02-01".into()).unwrap().unwrap().title,
            "Synced"
        );
    }
}
