//! `GET /v1/devotionals`

use axum::Json;
use axum::extract::rejection::QueryRejection;
use axum::extract::{Query, State};
use chrono::{DateTime, Utc};
use deadpool_postgres::Pool;
use selah_domain::{Devotional, DevotionalsResponse, KeyVerse};
use serde::Deserialize;
use tokio_postgres::Row;
use tokio_postgres::types::Json as DbJson;

use crate::error::ApiError;

/// Dated devotionals that changed at or after `$1`, or all of them when it is empty.
/// Undated ones are never sent.
const CHANGED_SINCE: &str = "
    SELECT to_char(date, 'YYYY-MM-DD') AS day, title, series, author, key_verse_reference,
           key_verse_translation, key_verse_text, body, blessing, prayer_points, readings,
           updated_at
    FROM devotionals
    WHERE date IS NOT NULL AND updated_at >= COALESCE($1, '-infinity'::timestamptz)
    ORDER BY date";

const BAD_TIME: ApiError =
    ApiError::BadRequest("updated_since must be a time such as 2026-12-28T20:16:02Z");

#[derive(Deserialize)]
pub struct Params {
    updated_since: Option<String>,
}

pub async fn list(
    State(db): State<Pool>,
    params: Result<Query<Params>, QueryRejection>,
) -> Result<Json<DevotionalsResponse>, ApiError> {
    let Query(params) = params.map_err(|_| BAD_TIME)?;
    let since = params
        .updated_since
        .as_deref()
        .map(parse_time)
        .transpose()?;

    let db = db.get().await?;
    // The clock is read first, on its own. Anything that changes after this moment is
    // newer than `server_time`, so the phone gets it next time.
    let server_time = db.query_one("SELECT now()", &[]).await?.try_get(0)?;
    let rows = db.query(CHANGED_SINCE, &[&since]).await?;
    let devotionals = rows.iter().map(to_devotional).collect::<Result<_, _>>()?;

    Ok(Json(DevotionalsResponse {
        devotionals,
        server_time,
    }))
}

fn parse_time(text: &str) -> Result<DateTime<Utc>, ApiError> {
    DateTime::parse_from_rfc3339(text)
        .map(|time| time.to_utc())
        .map_err(|_| BAD_TIME)
}

fn to_devotional(row: &Row) -> Result<Devotional, tokio_postgres::Error> {
    let DbJson(readings) = row.try_get("readings")?;
    Ok(Devotional {
        date: row.try_get("day")?,
        title: row.try_get("title")?,
        series: row.try_get("series")?,
        author: row.try_get("author")?,
        key_verse: KeyVerse {
            reference: row.try_get("key_verse_reference")?,
            translation: row.try_get("key_verse_translation")?,
            text: row.try_get("key_verse_text")?,
        },
        body: row.try_get("body")?,
        blessing: row.try_get("blessing")?,
        prayer_points: row.try_get("prayer_points")?,
        readings,
        updated_at: row.try_get("updated_at")?,
    })
}
