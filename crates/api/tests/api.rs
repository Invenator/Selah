//! Calls the routes the way a phone does.
//! Most of these need Postgres and are ignored by default: see crates/api/README.md.

mod common;

use std::time::Duration;

use axum::Router;
use axum::body::{Body, to_bytes};
use axum::http::{Request, StatusCode};
use common::with_database;
use serde_json::{Value, json};
use tokio_postgres::{Client, Config};
use tower::ServiceExt;

const LIST: &str = "/v1/devotionals";

async fn get(api: &Router, path: &str) -> (StatusCode, Value) {
    let request = Request::get(path).body(Body::empty()).unwrap();
    let reply = api.clone().oneshot(request).await.unwrap();
    let status = reply.status();
    let body = to_bytes(reply.into_body(), usize::MAX).await.unwrap();
    (status, serde_json::from_slice(&body).unwrap())
}

/// Calls the list and checks it worked. `since` is the last `server_time`.
async fn list(api: &Router, since: Option<&Value>) -> Value {
    let path = match since {
        Some(time) => format!("{LIST}?updated_since={}", time.as_str().unwrap()),
        None => LIST.to_string(),
    };
    let (status, body) = get(api, &path).await;
    assert_eq!(status, StatusCode::OK, "{body}");
    body
}

fn dates(body: &Value) -> Vec<&str> {
    let all = body["devotionals"].as_array().unwrap();
    all.iter().map(|d| d["date"].as_str().unwrap()).collect()
}

/// The routes, reading the same test database as `db`.
async fn api_on(db: &Client) -> Router {
    let row = db.query_one("SELECT current_database()::text", &[]).await;
    let name: String = row.unwrap().get(0);
    let mut config = common::local_server();
    config.dbname(name);
    api::router(api::pool(config))
}

/// The routes, with a database that isn't there.
fn api_without_database() -> Router {
    let mut config = Config::new();
    config.host("127.0.0.1").port(1);
    config.user("secret_user").password("secret_password");
    config.dbname("secret_database");
    api::router(api::pool(config))
}

const ADD: &str = "INSERT INTO devotionals (file_name, date, title, series, author,
        key_verse_reference, key_verse_translation, key_verse_text, body, blessing,
        prayer_points, readings)
    VALUES ($1, $2::text::date, 'IT IS TIME TO GO FORWARD', 'God''s Embassy | Daily Devotional',
        'Pastor Bod', 'Joshua 1:1-2', 'NKJV', 'Arise', 'Go **forward**.', 'God bless you.',
        '{Thank God,Ask for strength}', '[{\"book\": \"Genesis\", \"chapter\": 13}]')";

async fn add(db: &Client, file: &str, date: Option<&str>) {
    db.execute(ADD, &[&file, &date]).await.unwrap();
}

#[tokio::test]
async fn health_needs_no_database() {
    let (status, body) = get(&api_without_database(), "/health").await;
    assert_eq!(status, StatusCode::OK);
    assert_eq!(body, json!({ "status": "ok" }));
}

#[tokio::test]
async fn a_wrong_time_is_refused() {
    let api = api_without_database();
    for wrong in [
        "updated_since=yesterday",
        "updated_since=",
        "updated_since=2026-12-28",
        "updated_since=2026-12-28T20:16:02",
        "updated_since=2026-13-28T20:16:02Z",
        "updated_since=2026-12-28T20:16:02Z&updated_since=2026-12-28T20:16:02Z",
    ] {
        let (status, body) = get(&api, &format!("{LIST}?{wrong}")).await;
        assert_eq!(status, StatusCode::BAD_REQUEST, "{wrong}");
        let message = "updated_since must be a time such as 2026-12-28T20:16:02Z";
        assert_eq!(body, json!({ "error": message }));
    }
}

#[tokio::test]
async fn a_missing_database_gives_a_general_error() {
    let (status, body) = get(&api_without_database(), LIST).await;
    assert_eq!(status, StatusCode::INTERNAL_SERVER_ERROR);
    // The whole body, so nothing else can be in it.
    assert_eq!(body, json!({ "error": "Server error" }));
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_failing_query_gives_a_general_error() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        db.batch_execute("DROP TABLE devotionals").await.unwrap();
        let (status, body) = get(&api, LIST).await;
        assert_eq!(status, StatusCode::INTERNAL_SERVER_ERROR);
        assert_eq!(body, json!({ "error": "Server error" }));
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn the_first_sync_gets_every_dated_devotional_in_order() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        for date in ["2026-12-21", "2027-01-02", "2026-12-18"] {
            add(&db, date, Some(date)).await;
        }
        let body = list(&api, None).await;
        assert_eq!(dates(&body), ["2026-12-18", "2026-12-21", "2027-01-02"]);
        assert!(body["server_time"].as_str().unwrap().ends_with('Z'));
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn the_reply_has_exactly_the_agreed_fields() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        add(&db, "2026-12-18.md", Some("2026-12-18")).await;
        let mut body = list(&api, None).await;
        // The two times change on every run, so they are checked and then set.
        for time in [
            body["server_time"].take(),
            body["devotionals"][0]["updated_at"].take(),
        ] {
            let time = time.as_str().unwrap();
            assert!(chrono::DateTime::parse_from_rfc3339(time).is_ok(), "{time}");
        }
        // Names and types from crates/core/src/wire.rs, plus updated_at.
        let agreed = json!({
            "devotionals": [{
                "date": "2026-12-18",
                "title": "IT IS TIME TO GO FORWARD",
                "series": "God's Embassy | Daily Devotional",
                "author": "Pastor Bod",
                "key_verse": {
                    "reference": "Joshua 1:1-2",
                    "translation": "NKJV",
                    "text": "Arise",
                },
                "body": "Go **forward**.",
                "blessing": "God bless you.",
                "prayer_points": ["Thank God", "Ask for strength"],
                "readings": [{ "book": "Genesis", "chapter": 13 }],
                "updated_at": null,
            }],
            "server_time": null,
        });
        assert_eq!(body, agreed);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn an_undated_devotional_is_never_sent() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        let start = list(&api, None).await;
        add(&db, "the-gift-of-men.md", None).await;
        assert!(dates(&list(&api, None).await).is_empty());
        let changed = list(&api, Some(&start["server_time"])).await;
        assert!(dates(&changed).is_empty());
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn the_next_sync_gets_only_what_changed() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        add(&db, "a.md", Some("2026-12-18")).await;
        add(&db, "b.md", Some("2026-12-21")).await;
        let first = list(&api, None).await;

        let second = list(&api, Some(&first["server_time"])).await;
        assert!(dates(&second).is_empty(), "nothing has changed");

        let fix = "UPDATE devotionals SET title = 'Fixed' WHERE file_name = 'b.md'";
        db.batch_execute(fix).await.unwrap();
        let third = list(&api, Some(&second["server_time"])).await;
        assert_eq!(dates(&third), ["2026-12-21"]);
        assert_eq!(third["devotionals"][0]["title"], "Fixed");
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_change_at_exactly_the_given_time_is_sent() {
    with_database(|db| async move {
        let api = api_on(&db).await;
        add(&db, "a.md", Some("2026-12-18")).await;
        let first = list(&api, None).await;
        let again = list(&api, Some(&first["devotionals"][0]["updated_at"])).await;
        assert_eq!(dates(&again), ["2026-12-18"]);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_sync_during_an_import_waits_for_it() {
    with_database(|mut db| async move {
        let api = api_on(&db).await;
        // What the import tool must do: see decision 0015.
        let import = db.transaction().await.unwrap();
        let lock = "LOCK TABLE devotionals IN ACCESS EXCLUSIVE MODE";
        import.batch_execute(lock).await.unwrap();
        let row: [&(dyn tokio_postgres::types::ToSql + Sync); 2] = [&"a.md", &Some("2026-12-18")];
        import.execute(ADD, &row).await.unwrap();

        let sync = tokio::spawn(async move { list(&api, None).await });
        tokio::time::sleep(Duration::from_millis(300)).await;
        assert!(!sync.is_finished(), "it should wait for the import");
        import.commit().await.unwrap();
        assert_eq!(dates(&sync.await.unwrap()), ["2026-12-18"]);
    })
    .await;
}
