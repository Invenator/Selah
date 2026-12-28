//! When the 5:30 AM alert goes off, and which Firebase topic an Android phone listens to.

/// The daily alert, in the user's own time zone.
pub const ALERT_HOUR: u8 = 5;
pub const ALERT_MINUTE: u8 = 30;

/// One alert for an iPhone to schedule.
#[derive(Debug, Clone, PartialEq, uniffi::Record)]
pub struct AlertTime {
    pub date: String,
    pub hour: u8,
    pub minute: u8,
}

/// The Firebase topic for a time zone, e.g. `America/Toronto` becomes
/// `daily-alert-v1.America.Toronto`. Topic names can't hold "/" or "+".
#[uniffi::export]
pub fn alert_topic(time_zone: String) -> String {
    let zone = time_zone.replace('/', ".").replace('+', "~");
    format!("daily-alert-v1.{zone}")
}

/// True once the clock has reached the alert time.
pub fn is_past_alert(hour: u8, minute: u8) -> bool {
    (hour, minute) >= (ALERT_HOUR, ALERT_MINUTE)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn topics_match_the_server() {
        assert_eq!(
            alert_topic("America/Toronto".into()),
            "daily-alert-v1.America.Toronto"
        );
        assert_eq!(alert_topic("Etc/GMT+5".into()), "daily-alert-v1.Etc.GMT~5");
    }
}
