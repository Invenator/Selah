import Foundation
import UserNotifications

// Works out which 5:30 AM alerts the iPhone should be holding. The core picks the days.
enum DailyAlert {
    // An iPhone app can have about 64 waiting. This leaves plenty of room for the reminder.
    static let limit: UInt32 = 30

    private static let prefix = "daily-alert."

    static func id(_ date: String) -> String { prefix + date }

    static func isDaily(_ id: String) -> Bool { id.hasPrefix(prefix) }

    // `sent` holds alerts that already arrived, so flying west can't bring the same one twice.
    static func plan(
        at now: Date, in zone: TimeZone, sent: Set<String>, library: DevotionalLibraryProtocol
    ) throws -> [AlertTime] {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = zone
        let time = calendar.dateComponents([.hour, .minute], from: now)
        return try library.nextAlerts(
            today: Day.text(now, in: zone),
            hour: UInt8(time.hour ?? 0),
            minute: UInt8(time.minute ?? 0),
            limit: limit
        ).filter { !sent.contains($0.date) }
    }

    // An alert has arrived when its time has passed and the iPhone no longer holds it. Both are
    // checked: after flying west its first time can pass while it still waits for 5:30 here.
    static func sent(_ scheduled: [String: Date], waiting: Set<String>, now: Date) -> [String: Date] {
        scheduled.filter { $0.value <= now && !waiting.contains(id($0.key)) }
    }

    static func request(_ alert: AlertTime) -> UNNotificationRequest {
        let content = UNMutableNotificationContent()
        content.title = "Today's devotional is ready"
        content.body = "Take a few quiet minutes with God."
        content.sound = .default
        return UNNotificationRequest(identifier: id(alert.date), content: content, trigger: trigger(alert))
    }

    // No time zone is set, so it means 5:30 AM wherever the phone is.
    static func trigger(_ alert: AlertTime) -> UNCalendarNotificationTrigger {
        let parts = alert.date.split(separator: "-").compactMap { Int($0) }
        var when = DateComponents()
        if parts.count == 3 { (when.year, when.month, when.day) = (parts[0], parts[1], parts[2]) }
        when.hour = Int(alert.hour)
        when.minute = Int(alert.minute)
        // Phones set to another calendar would read 2026 as a different year.
        if Calendar.current.identifier != .gregorian { when.calendar = Calendar(identifier: .gregorian) }
        return UNCalendarNotificationTrigger(dateMatching: when, repeats: false)
    }
}
