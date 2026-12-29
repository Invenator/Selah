//! Brings the database in `DATABASE_URL` up to date. Safe to run again.

use std::error::Error;
use std::process::ExitCode;

use tokio_postgres::NoTls;

#[tokio::main]
async fn main() -> ExitCode {
    let Ok(url) = std::env::var("DATABASE_URL") else {
        eprintln!("DATABASE_URL is not set. See crates/api/README.md.");
        return ExitCode::FAILURE;
    };
    match run(&url).await {
        Ok(applied) => {
            println!("The database is up to date. Migrations applied: {applied}");
            ExitCode::SUCCESS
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

async fn run(url: &str) -> Result<usize, Box<dyn Error>> {
    let (mut db, connection) = tokio_postgres::connect(url, NoTls).await?;
    // The connection does the network work, so it runs beside the queries.
    tokio::spawn(connection);
    Ok(api::migrate(&mut db).await?)
}
