//! The JSON must keep the shape the phone core reads.

use import::backup::json;
use import::files::check;
use serde_json::Value;

#[test]
fn has_the_backup_sets_fields_and_only_dated_days() {
    let text = include_str!("../../../content/devotionals/2026-12-18.md");
    let dec_18 = check("2026-12-18.md", false, text).unwrap();
    let mut dec_17 = dec_18.clone();
    dec_17.date = Some("2026-12-17".to_string());
    let mut undated = dec_18.clone();
    undated.date = None;
    let files = [dec_18, dec_17, undated];

    let dates = |from| -> Vec<String> {
        let all: Value = serde_json::from_str(&json(&files, from)).unwrap();
        let days = all["devotionals"].as_array().unwrap().iter();
        days.map(|d| d["date"].as_str().unwrap().to_string())
            .collect()
    };
    assert_eq!(dates(None), ["2026-12-17", "2026-12-18"]);
    assert_eq!(dates(Some("2026-12-18")), ["2026-12-18"]);

    // The set the apps carry today.
    let seed: Value =
        serde_json::from_str(include_str!("../../core/seed/devotionals.json")).unwrap();
    let ours: Value = serde_json::from_str(&json(&files, None)).unwrap();
    let fields = |all: &Value| -> Vec<String> {
        let one = all["devotionals"][0].as_object().unwrap();
        one.keys().cloned().collect()
    };
    assert_eq!(fields(&ours), fields(&seed));
}
