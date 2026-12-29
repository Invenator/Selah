//! Connecting to Postgres and keeping its tables up to date.

use std::time::Duration;

use deadpool_postgres::{Manager, Pool, Runtime};
use tokio_postgres::{Client, Config, NoTls};

/// Lambda handles one request at a time in each copy of the server, so a few are plenty.
const MAX_CONNECTIONS: usize = 5;

/// Give up well before the phone does, which is after 20 seconds.
const CONNECT_TIMEOUT: Duration = Duration::from_secs(8);

/// Every file in `crates/api/migrations`, built into the program.
mod embedded {
    refinery::embed_migrations!("migrations");
}

/// Applies the migrations this database doesn't have yet. Safe to run again.
/// Returns how many it applied.
pub async fn migrate(db: &mut Client) -> Result<usize, refinery::Error> {
    let report = embedded::migrations::runner().run_async(db).await?;
    Ok(report.applied_migrations().len())
}

/// A small set of shared connections. Each opens when it is first needed.
// TODO: Neon needs an encrypted connection. Add TLS here when it is set up (task 4.2).
pub fn pool(config: Config) -> Pool {
    Pool::builder(Manager::new(config, NoTls))
        .max_size(MAX_CONNECTIONS)
        .wait_timeout(Some(CONNECT_TIMEOUT))
        .create_timeout(Some(CONNECT_TIMEOUT))
        .runtime(Runtime::Tokio1)
        .build()
        .expect("a pool with timeouts only needs a runtime, which is set above")
}
