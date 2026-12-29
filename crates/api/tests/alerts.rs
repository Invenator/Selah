//! The daily alert, from the database to Firebase. The Firebase here is a stand-in on this
//! computer. The test that needs Postgres is ignored by default: see crates/api/README.md.

mod common;

use std::io::{BufRead, BufReader, Read, Write};
use std::net::TcpListener;
use std::process::Command;
use std::sync::{Arc, Mutex};
use std::thread;

use api::Firebase;
use base64::prelude::{BASE64_URL_SAFE_NO_PAD, Engine};
use common::with_database;
use serde_json::{Value, json};

/// One request the stand-in got.
#[derive(Debug, Clone)]
struct Request {
    path: String,
    authorization: String,
    body: String,
}

/// Answers like Google, and remembers what it was asked. A message holding "refuse-me"
/// is refused.
fn stand_in() -> (String, Arc<Mutex<Vec<Request>>>) {
    let listener = TcpListener::bind("127.0.0.1:0").unwrap();
    let address = format!("http://{}", listener.local_addr().unwrap());
    let seen = Arc::new(Mutex::new(Vec::new()));
    let log = seen.clone();
    thread::spawn(move || {
        for stream in listener.incoming() {
            let log = log.clone();
            thread::spawn(move || {
                let mut stream = stream.unwrap();
                let mut reader = BufReader::new(stream.try_clone().unwrap());
                loop {
                    let mut first = String::new();
                    if reader.read_line(&mut first).unwrap_or(0) == 0 {
                        return;
                    }
                    let (mut length, mut authorization) = (0, String::new());
                    loop {
                        let mut line = String::new();
                        reader.read_line(&mut line).unwrap();
                        let Some((name, value)) = line.trim().split_once(':') else {
                            break;
                        };
                        match name.to_ascii_lowercase().as_str() {
                            "content-length" => length = value.trim().parse().unwrap(),
                            "authorization" => authorization = value.trim().to_string(),
                            _ => {}
                        }
                    }
                    let mut body = vec![0; length];
                    reader.read_exact(&mut body).unwrap();
                    let request = Request {
                        path: first.split(' ').nth(1).unwrap().to_string(),
                        authorization,
                        body: String::from_utf8(body).unwrap(),
                    };
                    let (status, reply) = if request.path == "/token" {
                        ("200 OK", json!({ "access_token": "a-pass" }))
                    } else if request.body.contains("refuse-me") {
                        ("403 Forbidden", json!({ "error": "not allowed" }))
                    } else {
                        ("200 OK", json!({ "name": "sent" }))
                    };
                    log.lock().unwrap().push(request);
                    let reply = reply.to_string();
                    write!(
                        stream,
                        "HTTP/1.1 {status}\r\nContent-Length: {}\r\n\r\n{reply}",
                        reply.len()
                    )
                    .unwrap();
                }
            });
        }
    });
    (address, seen)
}

/// A key made just for this test, so no private key is ever stored in this public repo.
fn throwaway_key() -> String {
    let made = Command::new("openssl")
        .args(["genrsa", "2048"])
        .output()
        .expect("this test needs openssl");
    assert!(made.status.success());
    json!({
        "project_id": "a-project",
        "client_email": "alerts@a-project.example",
        "private_key": String::from_utf8(made.stdout).unwrap(),
    })
    .to_string()
}

#[test]
fn it_signs_in_once_and_sends_every_message() {
    let (address, seen) = stand_in();
    let sign_in = format!("{address}/token");
    let firebase = Firebase::sign_in_at(&throwaway_key(), &sign_in, &address).unwrap();
    let messages: Vec<Value> = (0..20).map(|n| json!({ "n": n })).collect();
    firebase.send_all(&messages).unwrap();

    let seen = seen.lock().unwrap();
    assert_eq!(seen.len(), 21);
    let form = &seen[0].body;
    assert!(form.starts_with("grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Ajwt-bearer&"));
    let claims = form.split("assertion=").nth(1).unwrap().split('.').nth(1);
    let claims: Value =
        serde_json::from_slice(&BASE64_URL_SAFE_NO_PAD.decode(claims.unwrap()).unwrap()).unwrap();
    assert_eq!(claims["iss"], "alerts@a-project.example");
    assert_eq!(claims["aud"], sign_in.as_str());
    assert_eq!(
        claims["scope"],
        "https://www.googleapis.com/auth/firebase.messaging"
    );

    for request in &seen[1..] {
        assert_eq!(request.path, "/v1/projects/a-project/messages:send");
        assert_eq!(request.authorization, "Bearer a-pass");
    }
    let mut sent: Vec<&str> = seen[1..].iter().map(|r| r.body.as_str()).collect();
    sent.sort_unstable();
    let mut wanted: Vec<String> = messages.iter().map(Value::to_string).collect();
    wanted.sort_unstable();
    assert_eq!(sent, wanted);
}

#[test]
fn one_refusal_does_not_stop_the_rest() {
    let (address, seen) = stand_in();
    let sign_in = format!("{address}/token");
    let firebase = Firebase::sign_in_at(&throwaway_key(), &sign_in, &address).unwrap();
    let mut messages: Vec<Value> = (0..20).map(|n| json!({ "n": n })).collect();
    messages[0] = json!({ "n": "refuse-me" });

    let problem = firebase.send_all(&messages).unwrap_err();
    assert!(problem.starts_with("1 of 20 messages failed"), "{problem}");
    assert!(problem.contains("not allowed"), "{problem}");
    assert_eq!(seen.lock().unwrap().len(), 21);
}

#[test]
fn a_bad_key_is_never_repeated_in_the_error() {
    for key in [
        "secret-text",
        r#"{"private_key":"secret-text"}"#,
        r#"{"project_id":"p","client_email":"e","private_key":"secret-text"}"#,
    ] {
        let problem = Firebase::sign_in_at(key, "http://127.0.0.1:1", "http://127.0.0.1:1")
            .err()
            .unwrap();
        assert!(!problem.contains("secret-text"), "{problem}");
    }
}

#[tokio::test]
#[ignore = "needs Postgres"]
async fn only_a_day_with_a_devotional_alerts() {
    with_database(|db| async move {
        // 10:30 UTC is 5:30 AM in Toronto on December 29, and 00:30 on December 30 in
        // Kiritimati, so only places on the 29th are due.
        let slot = "2026-12-29T10:30:00Z".parse().unwrap();
        let toronto = "daily-alert-v1.America.Toronto";
        let topics = |all: &[Value]| -> Vec<String> {
            let topic = |m: &Value| m["message"]["topic"].as_str().unwrap().to_string();
            all.iter().map(topic).collect()
        };

        let none = api::alerts::messages(&db, slot, slot).await.unwrap();
        assert_eq!(none, Vec::<Value>::new());

        db.batch_execute(
            "INSERT INTO devotionals (file_name, date, title, series, author,
                key_verse_reference, key_verse_translation, key_verse_text, body, blessing,
                prayer_points, readings)
             VALUES ('a.md', '2026-12-29', 'T', 'S', 'A', 'R', 'NKJV', 'V', 'B', '', '{}', '[]'),
                    ('b.md', '2026-12-31', 'T', 'S', 'A', 'R', 'NKJV', 'V', 'B', '', '{}', '[]')",
        )
        .await
        .unwrap();
        let all = api::alerts::messages(&db, slot, slot).await.unwrap();
        assert!(topics(&all).contains(&toronto.to_string()), "{all:?}");
        assert!(
            all.iter()
                .all(|m| m["message"]["data"]["date"] == "2026-12-29")
        );

        // The next morning has no devotional.
        let next = "2026-12-30T10:30:00Z".parse().unwrap();
        let none = api::alerts::messages(&db, next, next).await.unwrap();
        assert!(!topics(&none).contains(&toronto.to_string()), "{none:?}");
    })
    .await;
}
