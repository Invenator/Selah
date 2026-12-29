//! Gives each test its own new database on a local Postgres, and deletes it afterwards.

use std::sync::atomic::{AtomicU32, Ordering};

use tokio_postgres::config::Host;
use tokio_postgres::{Client, Config, NoTls};

/// Runs `test` on a new, migrated database. Deletes the database even if the test fails.
pub async fn with_database<F>(test: impl FnOnce(Client) -> F)
where
    F: Future<Output = ()> + Send + 'static,
{
    static COUNT: AtomicU32 = AtomicU32::new(0);
    let n = COUNT.fetch_add(1, Ordering::Relaxed);
    let name = format!("selah_test_{}_{n}", std::process::id());

    let server = local_server();
    let admin = connect(&server).await;
    admin
        .batch_execute(&format!("CREATE DATABASE {name}"))
        .await
        .unwrap();

    let mut db = connect(server.clone().dbname(&name)).await;
    api::migrate(&mut db).await.unwrap();
    // A task of its own, so a failed check still lets us clean up below.
    let result = tokio::spawn(test(db)).await;

    admin
        .batch_execute(&format!("DROP DATABASE {name} WITH (FORCE)"))
        .await
        .unwrap();
    if let Err(failure) = result {
        std::panic::resume_unwind(failure.into_panic());
    }
}

/// The Postgres in `DATABASE_URL`. Stops if it isn't on this computer, so the tests
/// can never touch Neon.
pub fn local_server() -> Config {
    let url = std::env::var("DATABASE_URL").expect("set DATABASE_URL: see crates/api/README.md");
    let config: Config = url.parse().expect("DATABASE_URL is not a Postgres address");
    let local = config.get_hosts().iter().all(|host| match host {
        Host::Tcp(name) => ["localhost", "127.0.0.1", "::1"].contains(&name.as_str()),
        Host::Unix(_) => true,
    });
    // A separate numeric address would be used instead of the host name.
    assert!(
        local && config.get_hostaddrs().is_empty(),
        "the tests only run on a Postgres on this computer"
    );
    config
}

async fn connect(config: &Config) -> Client {
    let (client, connection) = config.connect(NoTls).await.unwrap();
    tokio::spawn(connection);
    client
}
