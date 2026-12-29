// Works out what the Past list, week strip and calendar show. They only ever see the
// devotionals the core says have opened, so none of them can hint at a later one.

// The opened devotionals, newest first, and the phone's date they were read on.
struct OpenedDays: Equatable, Sendable {
    let today: String
    let devotionals: [Summary]

    func day(_ date: String) -> CalendarDay {
        CalendarDay(date: date, isToday: date == today, canOpen: devotionals.contains { $0.date == date })
    }

    // Keeps the core's order, newest first.
    var months: [PastMonth] {
        devotionals.reduce(into: []) { months, devotional in
            let month = Day.month(of: devotional.date)
            if months.last?.month != month { months.append(PastMonth(month: month, devotionals: [])) }
            months[months.count - 1].devotionals.append(devotional)
        }
    }

    // This week, Sunday to Saturday.
    var week: [CalendarDay] {
        (0..<7).compactMap { Day.moved(today, by: $0 - Day.daysSinceSunday(today)) }.map(day)
    }

    var thisMonth: String { Day.month(of: today) }

    // The first month worth turning back to in the calendar.
    var firstMonth: String {
        min(devotionals.last.map { Day.month(of: $0.date) } ?? thisMonth, thisMonth)
    }

    // The month in rows of seven, starting on Sunday. Nil fills the gaps before and after.
    func weeks(of month: String) -> [[CalendarDay?]] {
        let first = "\(month)-01"
        let dates = (0..<31).compactMap { Day.moved(first, by: $0) }.filter { Day.month(of: $0) == month }
        var days: [CalendarDay?] = Array(repeating: nil, count: Day.daysSinceSunday(first)) + dates.map(day)
        while days.count % 7 != 0 { days.append(nil) }
        return stride(from: 0, to: days.count, by: 7).map { Array(days[$0..<$0 + 7]) }
    }
}

// canOpen is false for a future day and for a past day with no devotional alike.
struct CalendarDay: Equatable, Sendable {
    let date: String
    let isToday: Bool
    let canOpen: Bool

    // What VoiceOver reads.
    var spoken: String { isToday ? "Today, \(Day.written(date))" : Day.written(date) }
}

struct PastMonth: Equatable, Sendable {
    let month: String
    var devotionals: [Summary]
}
