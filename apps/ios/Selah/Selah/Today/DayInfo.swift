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
    // The user's own date. Test (Debug) builds use a fixed day, because no devotional is
    // stored after Dec 24. To try another day, add the launch argument `-today 2026-12-25`
    // in Xcode, or `-today real` for the iPhone's date. Release builds always use the real date.
    static func today() -> String {
        #if DEBUG
        let chosen = UserDefaults.standard.string(forKey: "today") ?? "2026-12-24"
        if chosen != "real" { return chosen }
        #endif
        return formatter("yyyy-MM-dd", .current).string(from: .now)
    }

    static func before(_ day: String) -> String? {
        let iso = formatter("yyyy-MM-dd", .gmt)
        return iso.date(from: day).map { iso.string(from: $0.addingTimeInterval(-24 * 60 * 60)) }
    }

    // "2026-12-24" becomes "Thursday, December 24".
    static func written(_ day: String) -> String {
        guard let date = formatter("yyyy-MM-dd", .gmt).date(from: day) else { return day }
        return formatter("EEEE, MMMM d", .gmt).string(from: date)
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
