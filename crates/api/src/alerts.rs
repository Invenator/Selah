//! The 5:30 AM alert: which time zones it is due in, and what Firebase is asked to send.

use chrono::{DateTime, NaiveDate, NaiveTime, TimeDelta, TimeZone, Timelike, Utc};
use chrono_tz::{TZ_VARIANTS, Tz};
use serde_json::{Value, json};
use tokio_postgres::{Client, Error};

/// The job runs this often. Every time zone is a multiple of 15 minutes from UTC.
const SLOT_MINUTES: u32 = 15;

/// The Firebase topic for a time zone. It must match `alert_topic` in the phone core,
/// which a test checks. Topic names can't hold "/" or "+".
pub fn topic(zone: &str) -> String {
    let zone = zone.replace('/', ".").replace('+', "~");
    format!("daily-alert-v1.{zone}")
}

/// One time zone whose alert is due, and the date there.
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Due {
    pub zone: Tz,
    pub date: NaiveDate,
}

/// The time zones where it is 5:30 to 5:44 at `slot`, including old names such as
/// `Asia/Calcutta`, which some phones still report.
pub fn due(slot: DateTime<Utc>) -> Vec<Due> {
    let due_there = |zone: &Tz| {
        let local = slot.with_timezone(zone);
        let on_time = local.hour() == 5 && (30..30 + SLOT_MINUTES).contains(&local.minute());
        on_time.then(|| Due {
            zone: *zone,
            date: local.date_naive(),
        })
    };
    TZ_VARIANTS.iter().filter_map(due_there).collect()
}

/// How long a phone that is offline may still get this alert: until its date ends.
/// Nothing once it has ended.
pub fn seconds_left(due: Due, now: DateTime<Utc>) -> Option<u64> {
    let midnight = due.date.succ_opt()?.and_time(NaiveTime::MIN);
    // Some zones change their clocks at midnight, so that time doesn't happen there.
    let end = due
        .zone
        .from_local_datetime(&midnight)
        .earliest()
        .or_else(|| {
            let later = midnight + TimeDelta::hours(1);
            due.zone.from_local_datetime(&later).earliest()
        })?;
    let left = (end.with_timezone(&Utc) - now).num_seconds();
    u64::try_from(left).ok().filter(|left| *left > 0)
}

/// What Firebase is asked to send. It carries no text: the app writes the alert itself,
/// after checking that the switch is on. `demo` lets the same date alert again.
pub fn message(due: Due, demo: bool, seconds: u64) -> Value {
    json!({ "message": {
        "topic": topic(due.zone.name()),
        "data": {
            "type": "daily_devotional",
            "date": due.date.to_string(),
            "demo": if demo { "1" } else { "0" },
        },
        "android": { "priority": "HIGH", "ttl": format!("{seconds}s") },
    }})
}

/// The messages to send for this slot. A time zone gets one only when its date has a
/// devotional, so an alert never promises one that isn't there.
pub async fn messages(
    db: &Client,
    slot: DateTime<Utc>,
    now: DateTime<Utc>,
) -> Result<Vec<Value>, Error> {
    let due = due(slot);
    let dates: Vec<NaiveDate> = due.iter().map(|due| due.date).collect();
    let found = db
        .query(
            "SELECT date FROM devotionals WHERE date = ANY($1)",
            &[&dates],
        )
        .await?;
    let found: Vec<NaiveDate> = found.iter().map(|row| row.get(0)).collect();

    Ok(due
        .into_iter()
        .filter(|due| found.contains(&due.date))
        .filter_map(|due| Some(message(due, false, seconds_left(due, now)?)))
        .collect())
}

#[cfg(test)]
mod tests {
    use std::collections::HashMap;

    use super::*;

    fn utc(time: &str) -> DateTime<Utc> {
        time.parse().unwrap()
    }

    fn date(date: &str) -> NaiveDate {
        date.parse().unwrap()
    }

    fn date_due(slot: &str, zone: Tz) -> Option<NaiveDate> {
        due(utc(slot))
            .into_iter()
            .find(|due| due.zone == zone)
            .map(|due| due.date)
    }

    #[test]
    fn each_person_gets_it_at_530_their_own_time() {
        let toronto = chrono_tz::America::Toronto;
        let lagos = chrono_tz::Africa::Lagos;
        assert_eq!(
            date_due("2026-12-29T10:30:00Z", toronto),
            Some(date("2026-12-29"))
        );
        assert_eq!(date_due("2026-12-29T10:30:00Z", lagos), None);
        assert_eq!(
            date_due("2026-12-29T04:30:00Z", lagos),
            Some(date("2026-12-29"))
        );
    }

    #[test]
    fn zones_that_are_not_on_the_hour_are_included() {
        // Nepal is 5 hours 45 minutes ahead, so its morning starts on the day before in UTC.
        assert_eq!(
            date_due("2026-12-28T23:45:00Z", chrono_tz::Asia::Kathmandu),
            Some(date("2026-12-29"))
        );
        assert_eq!(
            date_due("2026-12-29T00:00:00Z", chrono_tz::Asia::Kolkata),
            Some(date("2026-12-29"))
        );
    }

    #[test]
    fn old_zone_names_get_it_too() {
        let names: Vec<&str> = due(utc("2026-12-29T00:00:00Z"))
            .iter()
            .map(|due| due.zone.name())
            .collect();
        assert!(names.contains(&"Asia/Kolkata"));
        assert!(names.contains(&"Asia/Calcutta"));
    }

    /// Run as the schedule does, through the days when clocks change.
    #[test]
    fn every_zone_is_due_exactly_once_a_day() {
        // US clocks go back, US clocks go forward, Europe's go forward.
        for day in ["2026-11-01", "2027-03-14", "2027-03-28"] {
            let day = date(day);
            let start = day.and_time(NaiveTime::MIN).and_utc() - TimeDelta::days(2);
            let mut seen: HashMap<Tz, u32> = HashMap::new();
            for slot in 0..(5 * 24 * 4) {
                let slot = start + TimeDelta::minutes(i64::from(slot * SLOT_MINUTES));
                for due in due(slot).into_iter().filter(|due| due.date == day) {
                    *seen.entry(due.zone).or_default() += 1;
                }
            }
            for zone in TZ_VARIANTS {
                assert_eq!(seen.get(&zone), Some(&1), "{zone} on {day}");
            }
        }
    }

    #[test]
    fn topic_names_match_the_phones_and_firebase_takes_them() {
        for zone in TZ_VARIANTS {
            let ours = topic(zone.name());
            assert_eq!(ours, selah_core::alert_topic(zone.name().to_string()));
            let allowed = |c: char| c.is_ascii_alphanumeric() || "-_.~%".contains(c);
            assert!(ours.chars().all(allowed), "{ours}");
        }
    }

    #[test]
    fn some_slots_are_nobodys_morning_but_the_deploy_check_is_not_one() {
        assert_eq!(due(utc("2026-12-29T10:15:00Z")), vec![]);
        // The deploy runs the job for this time, so it must reach the database and Firebase.
        assert!(!due(utc("2000-01-01T00:00:00Z")).is_empty());
    }

    #[test]
    fn it_expires_at_local_midnight() {
        let due = Due {
            zone: chrono_tz::America::Toronto,
            date: date("2026-12-29"),
        };
        // From 5:30 AM to midnight.
        assert_eq!(seconds_left(due, utc("2026-12-29T10:30:00Z")), Some(66_600));
        assert_eq!(seconds_left(due, utc("2026-12-30T05:00:00Z")), None);
    }

    #[test]
    fn the_message_holds_what_the_android_app_reads() {
        let due = Due {
            zone: chrono_tz::America::Toronto,
            date: date("2026-12-29"),
        };
        assert_eq!(
            message(due, true, 60),
            json!({ "message": {
                "topic": "daily-alert-v1.America.Toronto",
                "data": { "type": "daily_devotional", "date": "2026-12-29", "demo": "1" },
                "android": { "priority": "HIGH", "ttl": "60s" },
            }})
        );
    }
}
