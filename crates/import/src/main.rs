//! The command line. Run it from the repo root: see crates/import/README.md.

use std::env;
use std::error::Error;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::ExitCode;

use import::files::{self, DevotionalFile};
use import::load::{self, Report};
use import::{backup, original, words};
use tokio_postgres::Config;

const FOLDER: &str = "content/devotionals";

const HELP: &str = "Run from the repo root:
  cargo run -p import -- check                    check every file
  cargo run -p import -- load                     check, then load into DATABASE_URL
  cargo run -p import -- json [--from 2026-12-18]  print the backup set
  cargo run -p import -- words                    compare with the originals";

#[tokio::main]
async fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    let args: Vec<&str> = args.iter().map(String::as_str).collect();
    let result = match args[..] {
        ["check"] => read().map(|files| println!("{} files are good.", files.len())),
        ["load"] => load().await,
        ["json"] => print_backup(None),
        ["json", "--from", date] => print_backup(Some(date)),
        ["words"] => compare_words(),
        _ => Err(HELP.into()),
    };
    match result {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("{error}");
            // The first line is often only "db error". The cause says what went wrong.
            if let Some(cause) = error.source() {
                eprintln!("Cause: {cause}");
            }
            ExitCode::FAILURE
        }
    }
}

/// Every file, or a list of everything that is wrong with them.
fn read() -> Result<Vec<DevotionalFile>, Box<dyn Error>> {
    let found = files::read_folder(Path::new(FOLDER))
        .map_err(|error| format!("{FOLDER} could not be read: {error}\n{HELP}"))?;
    found.map_err(|problems| {
        let lines: Vec<String> = problems.iter().map(ToString::to_string).collect();
        format!("{}\nProblems found: {}", lines.join("\n"), lines.len()).into()
    })
}

async fn load() -> Result<(), Box<dyn Error>> {
    let files = read()?;
    let url = env::var("DATABASE_URL")
        .map_err(|_| "DATABASE_URL is not set. See crates/import/README.md.")?;
    // The address may hold a password, so it is never printed.
    let config: Config = url
        .parse()
        .map_err(|_| "DATABASE_URL is not a valid Postgres address")?;
    if !api::confirm_if_remote(&config)? {
        return Err("Stopped. Nothing was loaded.".into());
    }
    let mut db = api::connect(config).await?;
    let report = load::load(&mut db, &files)
        .await
        .inspect_err(|_| eprintln!("Nothing was loaded."))?;
    print_report(&report);
    Ok(())
}

fn print_report(report: &Report) {
    println!(
        "Loaded. Added: {}. Changed: {}. Given a date: {}. Unchanged: {}.",
        report.added.len(),
        report.changed.len(),
        report.renamed.len(),
        report.unchanged
    );
    for file in &report.added {
        println!("  added {file}");
    }
    for file in &report.changed {
        println!("  changed {file}");
    }
    for (old, new) in &report.renamed {
        println!("  {old} is now {new}");
    }
    if !report.without_file.is_empty() {
        println!("In the database with no file, and left alone. If dated, phones still get them:");
        for file in &report.without_file {
            println!("  {file}");
        }
    }
}

fn print_backup(from: Option<&str>) -> Result<(), Box<dyn Error>> {
    if let Some(date) = from
        && !files::is_real_date(date)
    {
        return Err("--from needs a date such as 2026-12-18".into());
    }
    println!("{}", backup::json(&read()?, from));
    Ok(())
}

/// Lists every difference. It never fails because of one: a person decides.
fn compare_words() -> Result<(), Box<dyn Error>> {
    let files = read()?;
    let mut originals = originals()?;
    let mut to_check = 0;
    for file in &files {
        let stem = file.name.trim_end_matches(".md");
        println!("{stem}");
        let (ours, others) = originals
            .into_iter()
            .partition(|path| path.file_stem().is_some_and(|name| name == stem));
        originals = others;
        let [path] = &ours[..] else {
            println!("  CHECK: needs one original in raw/, found {}", ours.len());
            to_check += 1;
            continue;
        };
        let text = original::read(path).map_err(|e| format!("{}: {e}", path.display()))?;
        let found = words::compare(&text, file);
        for difference in &found.to_check {
            println!(
                "  CHECK: after \"{}\": original \"{}\", our file \"{}\"",
                difference.after, difference.missing, difference.added
            );
        }
        to_check += found.to_check.len();
        println!("  differs as expected: {}", found.expected.join(", "));
        let readings: Vec<String> = file
            .readings
            .iter()
            .map(|r| format!("{} {}", r.book, r.chapter))
            .collect();
        println!("  readings, original: {}", found.original_readings);
        println!("  readings, our file: {}", readings.join("; "));
    }
    for path in &originals {
        println!("CHECK: {} has no .md file", path.display());
        to_check += 1;
    }
    println!("Differences to check: {to_check}. Compare the readings by eye.");
    Ok(())
}

/// Every file in `raw/` except hidden ones.
fn originals() -> Result<Vec<PathBuf>, Box<dyn Error>> {
    let mut paths = Vec::new();
    for entry in fs::read_dir(Path::new(FOLDER).join("raw"))? {
        let path = entry?.path();
        let name = path.file_name().unwrap_or_default().to_string_lossy();
        if !name.starts_with('.') {
            paths.push(path);
        }
    }
    paths.sort();
    Ok(paths)
}
