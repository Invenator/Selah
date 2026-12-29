//! Starts the server: on AWS Lambda when it finds itself there, otherwise on this computer.

use std::env;
use std::net::Ipv4Addr;
use std::process::ExitCode;

use tokio::net::TcpListener;

/// AWS sets this inside every Lambda function.
const ON_LAMBDA: &str = "AWS_LAMBDA_RUNTIME_API";

#[tokio::main]
async fn main() -> ExitCode {
    tracing_subscriber::fmt().with_ansi(false).init();
    match run().await {
        Ok(()) => ExitCode::SUCCESS,
        Err(message) => {
            tracing::error!("could not start: {message}");
            ExitCode::FAILURE
        }
    }
}

async fn run() -> Result<(), String> {
    let url = env::var("DATABASE_URL")
        .map_err(|_| "DATABASE_URL is not set. See crates/api/README.md.")?;
    // The address may hold a password, so it is never printed.
    let config = url
        .parse()
        .map_err(|_| "DATABASE_URL is not a valid Postgres address")?;
    let router = api::router(api::pool(config));

    if env::var_os(ON_LAMBDA).is_some() {
        return lambda_http::run(router).await.map_err(|e| e.to_string());
    }

    let port: u16 = match env::var("PORT") {
        Ok(port) => port.parse().map_err(|_| "PORT must be a number")?,
        Err(_) => 8080,
    };
    // Only this computer can reach it.
    let listener = TcpListener::bind((Ipv4Addr::LOCALHOST, port))
        .await
        .map_err(|e| format!("port {port}: {e}"))?;
    tracing::info!("listening on http://localhost:{port}");
    axum::serve(listener, router)
        .await
        .map_err(|e| e.to_string())
}
