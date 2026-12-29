//! The server that sends devotionals to phones, and the timed job for the daily alert.

pub mod alerts;
mod database;
mod devotionals;
mod error;
mod firebase;

use axum::routing::get;
use axum::{Json, Router};
use deadpool_postgres::Pool;
use serde_json::{Value, json};

pub use database::{address, confirm_if_remote, connect, is_local, migrate, pool};
pub use firebase::Firebase;

/// Every route. The same router runs on a laptop and on AWS Lambda.
pub fn router(db: Pool) -> Router {
    Router::new()
        .route("/health", get(health))
        .route("/v1/devotionals", get(devotionals::list))
        .with_state(db)
}

/// Says the server is running. It leaves the database alone, so checking often
/// doesn't keep Neon awake.
async fn health() -> Json<Value> {
    Json(json!({ "status": "ok" }))
}
