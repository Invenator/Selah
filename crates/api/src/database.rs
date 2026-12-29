//! Connecting to Postgres and keeping its tables up to date.

use std::io::{self, IsTerminal, Write};
use std::sync::Arc;
use std::time::Duration;

use deadpool_postgres::{Manager, Pool, Runtime};
use rustls::{ClientConfig, RootCertStore};
use tokio_postgres::config::{Host, SslMode};
use tokio_postgres::{Client, Config, Error};
use tokio_postgres_rustls::MakeRustlsConnect;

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
pub fn pool(config: Config) -> Pool {
    let (config, tls) = secured(config);
    Pool::builder(Manager::new(config, tls))
        .max_size(MAX_CONNECTIONS)
        .wait_timeout(Some(CONNECT_TIMEOUT))
        .create_timeout(Some(CONNECT_TIMEOUT))
        .runtime(Runtime::Tokio1)
        .build()
        .expect("a pool with timeouts only needs a runtime, which is set above")
}

/// Opens one connection, for the command-line tools. The server uses [`pool`].
pub async fn connect(config: Config) -> Result<Client, Error> {
    let (mut config, tls) = secured(config);
    config.connect_timeout(CONNECT_TIMEOUT);
    let (client, connection) = config.connect(tls).await?;
    // The connection does the network work, so it runs beside the queries.
    tokio::spawn(connection);
    Ok(client)
}

/// The one place that decides about encryption. A Postgres on this computer is reached
/// without it. Any other must use it, whatever the address says: the library's own default
/// quietly carries on without encryption when the other side doesn't offer it.
fn secured(mut config: Config) -> (Config, MakeRustlsConnect) {
    config.ssl_mode(if is_local(&config) {
        SslMode::Disable
    } else {
        SslMode::Require
    });

    let authorities = RootCertStore {
        roots: webpki_roots::TLS_SERVER_ROOTS.to_vec(),
    };
    // Named here, because rustls won't guess when a build holds more than one.
    let encryption = Arc::new(rustls::crypto::aws_lc_rs::default_provider());
    let tls = ClientConfig::builder_with_provider(encryption)
        .with_safe_default_protocol_versions()
        .expect("aws_lc_rs supports the default TLS versions")
        .with_root_certificates(authorities)
        .with_no_client_auth();
    (config, MakeRustlsConnect::new(tls))
}

/// Whether this Postgres is on this computer.
pub fn is_local(config: &Config) -> bool {
    let local_names = config.get_hosts().iter().all(|host| match host {
        Host::Tcp(name) => ["localhost", "127.0.0.1", "::1"].contains(&name.as_str()),
        Host::Unix(_) => true,
    });
    // A separate numeric address would be used instead of the host name.
    local_names && config.get_hostaddrs().is_empty()
}

/// The host and database name, for showing to a person. Never the user or password.
pub fn address(config: &Config) -> String {
    let names = config.get_hosts().iter().map(|host| match host {
        Host::Tcp(name) => name.clone(),
        Host::Unix(path) => path.display().to_string(),
    });
    let numbers = config.get_hostaddrs().iter().map(ToString::to_string);
    let hosts: Vec<String> = names.chain(numbers).collect();
    let database = config.get_dbname().unwrap_or("not named");
    format!("host {}, database {database}", hosts.join(", "))
}

/// Before writing to a database that isn't on this computer, shows which one it is and
/// waits for a "yes". Says no when nobody is there to answer.
pub fn confirm_if_remote(config: &Config) -> io::Result<bool> {
    if is_local(config) {
        return Ok(true);
    }
    println!("This database is not on your computer: {}", address(config));
    println!("Never use the production branch by hand.");
    if !io::stdin().is_terminal() {
        println!("Run this in a terminal, so that a person can answer.");
        return Ok(false);
    }
    print!("Type yes to write to it: ");
    io::stdout().flush()?;
    let mut answer = String::new();
    io::stdin().read_line(&mut answer)?;
    Ok(answer.trim().eq_ignore_ascii_case("yes"))
}

#[cfg(test)]
mod tests {
    use super::*;

    fn mode(address: &str) -> SslMode {
        secured(address.parse().unwrap()).0.get_ssl_mode()
    }

    #[test]
    fn a_local_database_needs_no_encryption() {
        for address in [
            "postgres://localhost/selah_dev",
            "postgres://127.0.0.1/selah_dev",
            "host=/tmp dbname=selah_dev",
        ] {
            assert_eq!(mode(address), SslMode::Disable, "{address}");
        }
    }

    #[test]
    fn any_other_database_must_be_encrypted() {
        for address in [
            "postgres://db.example.com/selah",
            "postgres://db.example.com/selah?sslmode=disable",
            "postgres://db.example.com/selah?sslmode=prefer",
            // Localhost by name, but the number is what would be used.
            "host=localhost hostaddr=192.0.2.1 dbname=selah",
            "postgres://localhost,db.example.com/selah",
        ] {
            assert_eq!(mode(address), SslMode::Require, "{address}");
        }
    }

    #[test]
    fn the_address_shown_has_no_login() {
        let mut config: Config = "postgres://db.example.com/selah".parse().unwrap();
        config.user("secret_user").password("secret_password");
        let shown = address(&config);
        assert_eq!(shown, "host db.example.com, database selah");
    }
}
