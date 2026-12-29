//! Checks the rules of the `devotionals` table on a real Postgres.
//! Ignored by default because they need one: see crates/api/README.md.

mod common;

use common::with_database;
use tokio_postgres::{Client, Error};

/// Adds a row with this file name and date, and the same content every time.
async fn add(db: &Client, file: &str, date: Option<&str>) -> Result<u64, Error> {
    db.execute(
        "INSERT INTO devotionals (file_name, date, title, series, author, key_verse_reference,
             key_verse_translation, key_verse_text, body, blessing, prayer_points, readings)
         VALUES ($1, $2::text::date, 'Title', 'Series', 'Pastor Bod', 'Joshua 1:1-2',
             'NKJV', 'Arise', 'Body', '', '{Pray}', '[{\"book\": \"Genesis\", \"chapter\": 13}]')",
        &[&file, &date],
    )
    .await
}

/// The name of the table rule that stopped a write.
fn broken_rule(result: Result<u64, Error>) -> String {
    let error = result.expect_err("the write should have been stopped");
    let rule = error.as_db_error().and_then(|e| e.constraint());
    rule.expect("not stopped by a table rule").to_string()
}

/// Runs one update on the only row and says whether `updated_at` moved.
async fn moves_updated_at(db: &Client, change: &str) -> bool {
    // As text, so that every digit is compared.
    let read = "SELECT updated_at::text FROM devotionals";
    let before: String = db.query_one(read, &[]).await.unwrap().get(0);
    assert_eq!(db.execute(change, &[]).await.unwrap(), 1);
    let after: String = db.query_one(read, &[]).await.unwrap().get(0);
    before != after
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn running_the_migrations_again_changes_nothing() {
    with_database(|mut db| async move {
        add(&db, "a.md", None).await.unwrap();
        assert_eq!(api::migrate(&mut db).await.unwrap(), 0);
        let rows = db.query("SELECT 1 FROM devotionals", &[]).await.unwrap();
        assert_eq!(rows.len(), 1);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn many_devotionals_can_have_no_date() {
    with_database(|db| async move {
        add(&db, "a.md", None).await.unwrap();
        add(&db, "b.md", None).await.unwrap();
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_date_is_used_once() {
    with_database(|db| async move {
        add(&db, "a.md", Some("2026-12-18")).await.unwrap();
        let second = add(&db, "b.md", Some("2026-12-18")).await;
        assert_eq!(broken_rule(second), "devotionals_date_key");
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_file_is_stored_once() {
    with_database(|db| async move {
        add(&db, "a.md", None).await.unwrap();
        let second = add(&db, "a.md", Some("2026-12-18")).await;
        assert_eq!(broken_rule(second), "devotionals_file_name_key");
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn writing_the_same_content_keeps_updated_at() {
    with_database(|db| async move {
        add(&db, "a.md", Some("2026-12-18")).await.unwrap();
        for same in [
            "UPDATE devotionals SET title = title, body = 'Body', prayer_points = '{Pray}'",
            // The same reading with its fields the other way round.
            "UPDATE devotionals SET readings = '[{\"chapter\": 13, \"book\": \"Genesis\"}]'",
            "UPDATE devotionals SET updated_at = now() + interval '1 day'",
        ] {
            assert!(!moves_updated_at(&db, same).await, "{same}");
        }
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn every_change_a_phone_would_see_moves_updated_at() {
    with_database(|db| async move {
        add(&db, "a.md", None).await.unwrap();
        for change in [
            "UPDATE devotionals SET date = '2026-12-18'",
            "UPDATE devotionals SET title = 'New'",
            "UPDATE devotionals SET series = 'New'",
            "UPDATE devotionals SET author = 'New'",
            "UPDATE devotionals SET key_verse_reference = 'New'",
            "UPDATE devotionals SET key_verse_translation = 'New'",
            "UPDATE devotionals SET key_verse_text = 'New'",
            "UPDATE devotionals SET body = 'New'",
            "UPDATE devotionals SET blessing = 'New'",
            "UPDATE devotionals SET prayer_points = '{Pray,Give thanks}'",
            "UPDATE devotionals SET readings = '[]'",
            "UPDATE devotionals SET date = NULL",
        ] {
            assert!(moves_updated_at(&db, change).await, "{change}");
        }
    })
    .await;
}
