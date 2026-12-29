import Foundation

enum PartOfDay {
    case morning, afternoon, evening

    // Morning until noon, afternoon until 5 PM, then evening. Android uses the same hours.
    init(hour: Int) {
        switch hour {
        case ..<12: self = .morning
        case ..<17: self = .afternoon
        default: self = .evening
        }
    }

    static var now: PartOfDay {
        PartOfDay(hour: Calendar.current.component(.hour, from: .now))
    }

    var greeting: String {
        switch self {
        case .morning: "Good morning"
        case .afternoon: "Good afternoon"
        case .evening: "Good evening"
        }
    }
}

// Dates travel as YYYY-MM-DD text, the way the core wants them.
enum Day {
    // The iPhone's own date, in every build. To try another day from Xcode, add the launch
    // argument `-today 2026-12-29`. Release builds ignore it.
    static func today() -> String {
        #if DEBUG
        if let chosen = UserDefaults.standard.string(forKey: "today") { return chosen }
        #endif
        return formatter("yyyy-MM-dd", .current).string(from: .now)
    }

    static func before(_ day: String) -> String? {
        moved(day, by: -1)
    }

    static func moved(_ day: String, by days: Int) -> String? {
        date(day).map { text($0.addingTimeInterval(Double(days) * 24 * 60 * 60)) }
    }

    // "2026-12-24" becomes "Thursday, December 24".
    static func written(_ day: String) -> String {
        written(day, as: "EEEE, MMMM d")
    }

    // "2026-12-24" becomes "December 24, 2026".
    static func writtenWithYear(_ day: String) -> String {
        written(day, as: "MMMM d, yyyy")
    }

    // "2026-12-24" becomes "Thu".
    static func shortWeekday(_ day: String) -> String {
        written(day, as: "EEE")
    }

    // "2026-12-24" becomes "24".
    static func number(_ day: String) -> String {
        written(day, as: "d")
    }

    // Days since the last Sunday, so 0 to 6.
    static func daysSinceSunday(_ day: String) -> Int {
        (Int(written(day, as: "e")) ?? 1) - 1
    }

    // Months are the first part of a date: "2026-12".
    static func month(of day: String) -> String {
        String(day.prefix(7))
    }

    // "2026-12" becomes "December 2026".
    static func writtenMonth(_ month: String) -> String {
        written("\(month)-01", as: "MMMM yyyy")
    }

    private static func date(_ day: String) -> Date? {
        formatter("yyyy-MM-dd", .gmt).date(from: day)
    }

    private static func text(_ date: Date) -> String {
        formatter("yyyy-MM-dd", .gmt).string(from: date)
    }

    private static func written(_ day: String, as format: String) -> String {
        date(day).map { formatter(format, .gmt).string(from: $0) } ?? day
    }

    // The fixed locale keeps the ordinary calendar, even on phones set to another one.
    private static func formatter(_ format: String, _ zone: TimeZone) -> DateFormatter {
        let formatter = DateFormatter()
        formatter.locale = Locale(identifier: "en_US_POSIX")
        formatter.timeZone = zone
        formatter.dateFormat = format
        return formatter
    }
}
