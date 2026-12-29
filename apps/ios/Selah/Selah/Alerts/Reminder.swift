import Foundation
import UserNotifications

// The two alerts someone can switch on. Each one works without the other.
enum AlertKind {
    case daily, reminder
}

// The user's own reminder: every day at the time they picked, wherever the phone is.
enum Reminder {
    static let id = "reminder"

    static func request(hour: UInt8, minute: UInt8) -> UNNotificationRequest {
        let content = UNMutableNotificationContent()
        content.title = "Time for your devotional"
        content.body = "Your reminder to read today."
        content.sound = .default
        let when = DateComponents(hour: Int(hour), minute: Int(minute))
        let trigger = UNCalendarNotificationTrigger(dateMatching: when, repeats: true)
        return UNNotificationRequest(identifier: id, content: content, trigger: trigger)
    }
}

extension Settings {
    // The daily alert is saved as on before iOS has been asked, so that allowing alerts starts it.
    // Someone who first allows them for one switch should get only that one.
    mutating func turn(_ kind: AlertKind, on: Bool, hadPermission: Bool) {
        if on, !hadPermission { (dailyAlert, reminder) = (false, false) }
        switch kind {
        case .daily: dailyAlert = on
        case .reminder: reminder = on
        }
    }

    // The time as a moment on a plain day, which is what the time wheel works with.
    var reminderTime: Date {
        get {
            Calendar.current.date(from: DateComponents(
                year: 2001, month: 1, day: 1, hour: Int(reminderHour), minute: Int(reminderMinute)
            )) ?? .now
        }
        set {
            let time = Calendar.current.dateComponents([.hour, .minute], from: newValue)
            reminderHour = UInt8(time.hour ?? 0)
            reminderMinute = UInt8(time.minute ?? 0)
        }
    }
}
