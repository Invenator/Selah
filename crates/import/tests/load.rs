//! Loads devotionals into a real Postgres.
//! Ignored by default because it needs one: see crates/import/README.md.

// The same test databases the API's tests use.
#[path = "../../api/tests/common/mod.rs"]
mod common;

use common::with_database;
use import::files::{DevotionalFile, check};
use import::load::{LoadError, Report, load};
use tokio_postgres::Client;

/// The Pastor's devotional for 18 December, as it is in the repo.
fn dec_18() -> DevotionalFile {
    let text = include_str!("../../../content/devotionals/2026-12-18.md");
    check("2026-12-18.md", false, text).unwrap()
}

fn undated(name: &str, title: &str) -> DevotionalFile {
    DevotionalFile {
        name: name.to_string(),
        date: None,
        title: title.to_string(),
        ..dec_18()
    }
}

fn dated(date: &str, title: &str) -> DevotionalFile {
    DevotionalFile {
        name: format!("{date}.md"),
        date: Some(date.to_string()),
        title: title.to_string(),
        ..dec_18()
    }
}

/// Every row as (id, file name, date, updated_at), in the order they were added.
async fn rows(db: &Client) -> Vec<(i64, String, Option<String>, String)> {
    let read = "SELECT id, file_name, date::text, updated_at::text FROM devotionals ORDER BY id";
    let rows = db.query(read, &[]).await.unwrap();
    rows.iter()
        .map(|r| (r.get(0), r.get(1), r.get(2), r.get(3)))
        .collect()
}

fn unclear(result: Result<Report, LoadError>) -> String {
    match result {
        Err(LoadError::Unclear(messages)) => messages.join("\n"),
        other => panic!("should have stopped as unclear: {other:?}"),
    }
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn dec_18_twice_then_changed() {
    with_database(|mut db| async move {
        let mut file = dec_18();
        let first = load(&mut db, &[file.clone()]).await.unwrap();
        assert_eq!(first.added, ["2026-12-18.md"]);
        let before = rows(&db).await;

        let second = load(&mut db, &[file.clone()]).await.unwrap();
        assert_eq!((second.unchanged, second.added.len()), (1, 0));
        assert_eq!(rows(&db).await, before);

        file.blessing = "God bless you.".to_string();
        let third = load(&mut db, &[file]).await.unwrap();
        assert_eq!(third.changed, ["2026-12-18.md"]);
        let after = rows(&db).await;
        assert_eq!(after.len(), 1);
        assert_eq!(after[0].0, before[0].0);
        assert_ne!(after[0].3, before[0].3);
        let read = "SELECT blessing, readings->0->>'book' FROM devotionals";
        let row = db.query_one(read, &[]).await.unwrap();
        assert_eq!(row.get::<_, &str>(0), "God bless you.");
        assert_eq!(row.get::<_, &str>(1), "Genesis");
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn undated_files_have_no_date_and_no_copies() {
    with_database(|mut db| async move {
        let files = [undated("a.md", "A"), undated("b.md", "B")];
        load(&mut db, &files).await.unwrap();
        let before = rows(&db).await;
        assert!(before.iter().all(|row| row.2.is_none()));
        assert_eq!(load(&mut db, &files).await.unwrap().unchanged, 2);
        assert_eq!(rows(&db).await, before);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn an_undated_devotional_gets_a_date() {
    with_database(|mut db| async move {
        let old = undated("the-gift.md", "The Gift");
        load(&mut db, &[old]).await.unwrap();
        let before = rows(&db).await;

        let new = dated("2027-01-05", "THE  GIFT");
        let report = load(&mut db, &[new]).await.unwrap();
        let names = ("the-gift.md".to_string(), "2027-01-05.md".to_string());
        assert_eq!(report.renamed, [names]);
        assert!(report.without_file.is_empty() && report.added.is_empty());
        let after = rows(&db).await;
        assert_eq!(after.len(), 1);
        assert_eq!(after[0].0, before[0].0);
        assert_eq!(after[0].2.as_deref(), Some("2027-01-05"));
        // Phones ask for what changed, so this must move for them to get it.
        assert_ne!(after[0].3, before[0].3);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn stops_when_several_rows_or_files_match() {
    with_database(|mut db| async move {
        let twins = [undated("a.md", "Same"), undated("b.md", "same")];
        load(&mut db, &twins).await.unwrap();
        let before = rows(&db).await;
        let found = unclear(load(&mut db, &[dated("2027-01-05", "Same")]).await);
        assert!(found.contains("2027-01-05.md") && found.contains("a.md, b.md"));
        assert_eq!(rows(&db).await, before);
    })
    .await;
    with_database(|mut db| async move {
        load(&mut db, &[undated("a.md", "Same")]).await.unwrap();
        let files = [dated("2027-01-05", "Same"), dated("2027-01-06", "Same")];
        let found = unclear(load(&mut db, &files).await);
        assert!(found.contains("2027-01-05.md and 2027-01-06.md"));
        assert_eq!(rows(&db).await.len(), 1);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_dated_row_or_one_with_its_own_file_is_never_taken_over() {
    with_database(|mut db| async move {
        let first = [dated("2027-01-04", "Same"), undated("a.md", "Same")];
        load(&mut db, &first).await.unwrap();
        // a.md is still in the folder, with a new title.
        let files = [
            dated("2027-01-04", "Same"),
            dated("2027-01-05", "Same"),
            undated("a.md", "Other"),
        ];
        let report = load(&mut db, &files).await.unwrap();
        assert_eq!(report.added, ["2027-01-05.md"]);
        assert_eq!(report.changed, ["a.md"]);
        assert!(report.renamed.is_empty());
        assert_eq!(rows(&db).await.len(), 3);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn one_refused_file_undoes_the_whole_load() {
    with_database(|mut db| async move {
        load(&mut db, &[undated("a.md", "A")]).await.unwrap();
        let before = rows(&db).await;
        // Postgres can't store this character, so the last file fails.
        let files = [dated("2027-01-05", "A"), dated("2027-01-06", "B\0")];
        let error = load(&mut db, &files).await.unwrap_err();
        assert!(error.to_string().starts_with("2027-01-06.md: "), "{error}");
        assert_eq!(rows(&db).await, before);
    })
    .await;
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn a_row_whose_file_is_gone_is_listed_and_kept() {
    with_database(|mut db| async move {
        load(&mut db, &[dec_18()]).await.unwrap();
        let report = load(&mut db, &[undated("a.md", "A")]).await.unwrap();
        assert_eq!(report.without_file, ["2026-12-18.md"]);
        assert_eq!(rows(&db).await.len(), 2);
    })
    .await;
}
