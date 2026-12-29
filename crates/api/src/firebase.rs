//! Sends messages through Firebase, with Google's two plain web requests: one to sign in
//! and one for each message. The key is never printed, and neither is anything holding it.

use std::thread;
use std::time::Duration;

use chrono::Utc;
use jsonwebtoken::{Algorithm, EncodingKey, Header, encode};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use ureq::Agent;

/// Where a service account signs in, and where messages go.
const SIGN_IN: &str = "https://oauth2.googleapis.com/token";
const MESSAGES: &str = "https://fcm.googleapis.com";

/// The only thing the sign-in may be used for.
const SCOPE: &str = "https://www.googleapis.com/auth/firebase.messaging";

/// How many messages are on their way at once.
const AT_ONCE: usize = 8;

/// The fields used from the key file that Firebase gives out.
#[derive(Deserialize)]
struct ServiceAccount {
    project_id: String,
    client_email: String,
    private_key: String,
}

#[derive(Serialize)]
struct Claims<'a> {
    iss: &'a str,
    scope: &'a str,
    aud: &'a str,
    iat: i64,
    exp: i64,
}

#[derive(Deserialize)]
struct SignedIn {
    access_token: String,
}

/// A signed-in sender. Google's access lasts an hour, far longer than one run.
pub struct Firebase {
    agent: Agent,
    url: String,
    token: String,
}

impl Firebase {
    /// `key` is the whole service account key, as JSON. This blocks while Google answers.
    pub fn sign_in(key: &str) -> Result<Self, String> {
        Self::sign_in_at(key, SIGN_IN, MESSAGES)
    }

    /// The same, against other addresses, for tests.
    pub fn sign_in_at(key: &str, sign_in: &str, messages: &str) -> Result<Self, String> {
        // The parser's own message can quote the key, so it is left out.
        let account: ServiceAccount = serde_json::from_str(key)
            .map_err(|_| "the Firebase key is not a service account key file")?;
        let signer = EncodingKey::from_rsa_pem(account.private_key.as_bytes())
            .map_err(|_| "the private key in the Firebase key file can't be read")?;
        let now = Utc::now().timestamp();
        let claims = Claims {
            iss: &account.client_email,
            scope: SCOPE,
            aud: sign_in,
            iat: now,
            exp: now + 3600,
        };
        let assertion = encode(&Header::new(Algorithm::RS256), &claims, &signer)
            .map_err(|_| "could not sign the Firebase sign-in")?;

        let agent: Agent = Agent::config_builder()
            .timeout_global(Some(Duration::from_secs(10)))
            // Keeps Google's explanation when it says no.
            .http_status_as_error(false)
            .build()
            .into();
        let mut reply = agent
            .post(sign_in)
            .send_form([
                ("grant_type", "urn:ietf:params:oauth:grant-type:jwt-bearer"),
                ("assertion", assertion.as_str()),
            ])
            .map_err(|e| format!("could not reach Google to sign in: {e}"))?;
        let status = reply.status();
        let body = reply.body_mut().read_to_string().unwrap_or_default();
        if !status.is_success() {
            return Err(format!("Google refused the sign-in ({status}): {body}"));
        }
        let signed_in: SignedIn = serde_json::from_str(&body)
            .map_err(|_| "Google's sign-in reply had no access token")?;

        Ok(Self {
            agent,
            url: format!(
                "{messages}/v1/projects/{}/messages:send",
                account.project_id
            ),
            token: signed_in.access_token,
        })
    }

    pub fn send(&self, message: &Value) -> Result<(), String> {
        let mut reply = self
            .agent
            .post(&self.url)
            .header("Authorization", format!("Bearer {}", self.token))
            .header("Content-Type", "application/json")
            .send(message.to_string())
            .map_err(|e| format!("could not reach Firebase: {e}"))?;
        let status = reply.status();
        if status.is_success() {
            return Ok(());
        }
        let body = reply.body_mut().read_to_string().unwrap_or_default();
        Err(format!("Firebase refused the message ({status}): {body}"))
    }

    /// Sends them all, a few at a time, and carries on past a failure. An error says how
    /// many failed and why the first one did.
    pub fn send_all(&self, messages: &[Value]) -> Result<(), String> {
        let share = messages.len().div_ceil(AT_ONCE).max(1);
        let failures: Vec<String> = thread::scope(|scope| {
            let senders: Vec<_> = messages
                .chunks(share)
                .map(|some| {
                    scope.spawn(move || {
                        let failed = some.iter().filter_map(|m| self.send(m).err());
                        failed.collect::<Vec<_>>()
                    })
                })
                .collect();
            senders
                .into_iter()
                .flat_map(|sender| sender.join().expect("sending doesn't panic"))
                .collect()
        });
        match failures.first() {
            None => Ok(()),
            Some(first) => Err(format!(
                "{} of {} messages failed. The first: {first}",
                failures.len(),
                messages.len()
            )),
        }
    }
}
