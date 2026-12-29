//! The timed job for the 5:30 AM alert. AWS runs it every 15 minutes.

use std::env;

use api::Firebase;
use chrono::{DateTime, Utc};
use lambda_http::lambda_runtime::{self, LambdaEvent};
use lambda_http::{Error, service_fn};
use serde_json::Value;

#[tokio::main]
async fn main() -> Result<(), Error> {
    tracing_subscriber::fmt().with_ansi(false).init();
    lambda_runtime::run(service_fn(|event| async move {
        // Returning an error makes AWS try again, twice. Phones show one alert a day, so
        // a message that arrives twice does no harm.
        // The long form names the cause, such as why the database refused. It holds no secret.
        run(event).await.inspect_err(|e| tracing::error!("{e:?}"))
    }))
    .await
}

async fn run(event: LambdaEvent<Value>) -> Result<(), Error> {
    // The time the run was meant for, so a late or repeated run sends the same alerts.
    let now = Utc::now();
    let slot = match event.payload["time"].as_str() {
        Some(time) => DateTime::parse_from_rfc3339(time)?.to_utc(),
        None => now,
    };
    // Some quarter hours are nobody's 5:30 AM. Leaving the database alone then lets it sleep.
    if api::alerts::due(slot).is_empty() {
        return Ok(());
    }
    // Neither value is ever printed.
    let url = env::var("DATABASE_URL").map_err(|_| "DATABASE_URL is not set")?;
    let key =
        env::var("FIREBASE_SERVICE_ACCOUNT").map_err(|_| "FIREBASE_SERVICE_ACCOUNT is not set")?;
    let config = url
        .parse()
        .map_err(|_| "DATABASE_URL is not a valid Postgres address")?;

    let db = api::connect(config).await?;
    let messages = api::alerts::messages(&db, slot, now).await?;
    let count = messages.len();
    // Signs in even with nothing to send, so a bad key shows at once and not on the day.
    // Both steps wait on the network, so they get a thread of their own.
    tokio::task::spawn_blocking(move || Firebase::sign_in(&key)?.send_all(&messages)).await??;
    tracing::info!("sent the alert to {count} time zones");
    Ok(())
}
