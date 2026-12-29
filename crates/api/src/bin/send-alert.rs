//! Sends today's alert to one time zone now, for demos and tests.
//!
//! It skips the once-a-day check, so it can be sent again. Asks first; `--yes` skips that.

use std::io::{self, IsTerminal, Write};
use std::process::ExitCode;

use api::Firebase;
use api::alerts::{Due, message, seconds_left, topic};
use chrono::Utc;
use chrono_tz::Tz;

const USAGE: &str = "Usage: send-alert <time zone> [--yes], for example send-alert America/Toronto";

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match run(&args) {
        Ok(()) => ExitCode::SUCCESS,
        Err(message) => {
            eprintln!("{message}");
            ExitCode::FAILURE
        }
    }
}

fn run(args: &[String]) -> Result<(), String> {
    let (zone, ask) = match args.iter().map(String::as_str).collect::<Vec<_>>()[..] {
        [zone] => (zone, true),
        [zone, "--yes"] => (zone, false),
        _ => return Err(USAGE.to_string()),
    };
    let zone: Tz = zone
        .parse()
        .map_err(|_| format!("{zone} is not a time zone name. {USAGE}"))?;
    let key = key()?;

    let now = Utc::now();
    let due = Due {
        zone,
        date: now.with_timezone(&zone).date_naive(),
    };
    let seconds = seconds_left(due, now).ok_or("That day has just ended there")?;

    println!(
        "This shows the alert on every Android phone on the topic {} that has the daily alert on.",
        topic(zone.name())
    );
    println!("It does not check that today has a devotional.");
    if ask && !says_yes()? {
        return Err("Stopped. Nothing was sent.".to_string());
    }
    Firebase::sign_in(&key)?.send(&message(due, true, seconds))?;
    println!("Sent, for {}.", due.date);
    Ok(())
}

/// The key, from its own variable or from the file Google's tools look for.
fn key() -> Result<String, String> {
    if let Ok(key) = std::env::var("FIREBASE_SERVICE_ACCOUNT") {
        return Ok(key);
    }
    let path = std::env::var("GOOGLE_APPLICATION_CREDENTIALS").map_err(
        |_| "Set GOOGLE_APPLICATION_CREDENTIALS to the path of the Firebase key file. See crates/api/README.md.",
    )?;
    std::fs::read_to_string(&path).map_err(|e| format!("could not read the key file: {e}"))
}

fn says_yes() -> Result<bool, String> {
    if !io::stdin().is_terminal() {
        return Err("Run this in a terminal, or add --yes.".to_string());
    }
    print!("Type yes to send it: ");
    let mut answer = String::new();
    io::stdout()
        .flush()
        .and_then(|()| io::stdin().read_line(&mut answer))
        .map_err(|e| e.to_string())?;
    Ok(answer.trim().eq_ignore_ascii_case("yes"))
}
