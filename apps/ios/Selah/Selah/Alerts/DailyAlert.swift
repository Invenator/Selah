import Foundation
import UserNotifications

// Works out which 5:30 AM alerts the iPhone should be holding. The core picks the days.
enum DailyAlert {
    // An iPhone app can have about 64 waiting. This leaves plenty of room for the reminder.
    static let limit: UInt32 = 30

    private static let prefix = "daily-alert."

    static func id(_ date: String) -> String { prefix + date }

    static func isDaily(_ id: String) -> Bool { id.hasPrefix(prefix) }

    // Every alert still to come by this phone's clock.
    static func plan(at now: Date, in zone: TimeZone, library: DevotionalLibraryProtocol) throws -> [AlertTime] {
        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = zone
        let time = calendar.dateComponents([.hour, .minute], from: now)
        return try library.nextAlerts(
            today: Day.text(now, in: zone),
            hour: UInt8(time.hour ?? 0),
            minute: UInt8(time.minute ?? 0),
            limit: limit
        )
    }

    // The alerts that already arrived, so crossing time zones can't bring the same one twice.
    // One still waiting never arrived. Otherwise it did if any of these is true: its first time
    // has passed, it is in Notification Center, or 5:30 on its date has passed here.
    static func sent(
        _ scheduled: [String: Date], waiting: Set<String>, delivered: Set<String>,
        planned: Set<String>, today: String, now: Date
    ) -> [String: Date] {
        scheduled.filter { date, due in
            !waiting.contains(id(date))
                && (due <= now || delivered.contains(id(date)) || (date <= today && !planned.contains(date)))
        }
    }

    static func request(_ alert: AlertTime) -> UNNotificationRequest {
        let content = UNMutableNotificationContent()
        content.title = "Today's devotional is ready"
        content.body = "Take a few quiet minutes with God."
        content.sound = .default
        return UNNotificationRequest(identifier: id(alert.date), content: content, trigger: trigger(alert))
    }

    static func trigger(_ alert: AlertTime) -> UNCalendarNotificationTrigger {
        UNCalendarNotificationTrigger(dateMatching: when(alert, in: .current), repeats: false)
    }

    // No time zone or calendar is set, because a calendar brings its own time zone. So it means
    // 5:30 AM wherever the phone is.
    static func when(_ alert: AlertTime, in calendar: Calendar) -> DateComponents {
        let parts = alert.date.split(separator: "-").compactMap { Int($0) }
        var when = DateComponents()
        if parts.count == 3 { (when.year, when.month, when.day) = (parts[0], parts[1], parts[2]) }
        // A phone set to the Buddhist calendar, say, calls 2026 the year 2569.
        if calendar.identifier != .gregorian {
            var gregorian = Calendar(identifier: .gregorian)
            gregorian.timeZone = calendar.timeZone
            when.hour = 12 // midday is on the right date whatever the clocks do
            if let midday = gregorian.date(from: when) {
                when = calendar.dateComponents([.era, .year, .month, .day], from: midday)
                when.isLeapMonth = nil
            }
        }
        when.hour = Int(alert.hour)
        when.minute = Int(alert.minute)
        return when
    }
}
