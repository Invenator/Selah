//! Brings the database in `DATABASE_URL` up to date. Safe to run again.
//!
//! Asks first when the database isn't on this computer. `--yes` skips the question, for
//! an automatic deploy.

use std::error::Error;
use std::process::ExitCode;

use tokio_postgres::Config;

#[tokio::main]
async fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let skip_question = match args.iter().map(String::as_str).collect::<Vec<_>>()[..] {
        [] => false,
        ["--yes"] => true,
        _ => {
            eprintln!("The only option is --yes, which skips the question.");
            return ExitCode::FAILURE;
        }
    };
    let Ok(url) = std::env::var("DATABASE_URL") else {
        eprintln!("DATABASE_URL is not set. See crates/api/README.md.");
        return ExitCode::FAILURE;
    };
    // The address may hold a password, so it is never printed.
    let Ok(config) = url.parse::<Config>() else {
        eprintln!("DATABASE_URL is not a valid Postgres address");
        return ExitCode::FAILURE;
    };
    match run(config, skip_question).await {
        Ok(Some(applied)) => {
            println!("The database is up to date. Migrations applied: {applied}");
            ExitCode::SUCCESS
        }
        Ok(None) => {
            eprintln!("Stopped. Nothing was changed.");
            ExitCode::FAILURE
        }
        Err(error) => {
            eprintln!("Migration failed: {error}");
            // The first line is often only "db error". The cause says what went wrong.
            if let Some(cause) = error.source() {
                eprintln!("Cause: {cause}");
            }
            ExitCode::FAILURE
        }
    }
}

/// How many migrations were applied, or nothing if the person said no.
async fn run(config: Config, skip_question: bool) -> Result<Option<usize>, Box<dyn Error>> {
    if !skip_question && !api::confirm_if_remote(&config)? {
        return Ok(None);
    }
    let mut db = api::connect(config).await?;
    Ok(Some(api::migrate(&mut db).await?))
}
