import Testing
@testable import Selah

// The same checks as Android's OpenedDaysTest.
struct OpenedDaysTests {
    // Newest first, as the core returns them.
    private func opened(_ today: String, _ dates: String...) -> OpenedDays {
        OpenedDays(today: today, devotionals: dates.map { Summary(date: $0, title: "Title", reference: "Joshua 1:1") })
    }

    @Test func groupsByMonthNewestFirstAcrossTheNewYear() {
        let months = opened("2027-01-02", "2027-01-02", "2027-01-01", "2026-12-31").months
        #expect(months.map(\.month) == ["2027-01", "2026-12"])
        #expect(months[0].devotionals.map(\.date) == ["2027-01-02", "2027-01-01"])
    }

    @Test(arguments: ["2026-12-20", "2026-12-24", "2026-12-26"])
    func weekRunsSundayToSaturday(today: String) {
        let week = opened(today).week
        #expect(week.count == 7)
        #expect(week.first?.date == "2026-12-20")
        #expect(week.last?.date == "2026-12-26")
    }

    @Test func onlyDaysWithAnOpenedDevotionalCanBePicked() {
        let week = opened("2026-12-24", "2026-12-24", "2026-12-22").week
        #expect(week.filter(\.canOpen).map(\.date) == ["2026-12-22", "2026-12-24"])
        #expect(week.filter(\.isToday).map(\.date) == ["2026-12-24"])
    }

    // Dec 28 is saved in the backup set but hasn't opened on Dec 24.
    @Test func futureDaysLookLikeAnyDayWithoutADevotional() throws {
        let opened = OpenedDays(today: "2026-12-24", devotionals: try library().past(today: "2026-12-24"))
        #expect(opened.devotionals.map(\.date) == ["2026-12-24", "2026-12-23", "2026-12-22", "2026-12-21", "2026-12-18"])
        for date in ["2026-12-20", "2026-12-25", "2026-12-28"] {
            #expect(opened.day(date) == CalendarDay(date: date, isToday: false, canOpen: false))
        }
    }

    @Test func monthFillsWholeWeeksStartingOnSunday() {
        let december = opened("2026-12-24").weeks(of: "2026-12")
        #expect(december.allSatisfy { $0.count == 7 })
        #expect(december[0].map { $0?.date.suffix(2) } == [nil, nil, "01", "02", "03", "04", "05"])
        #expect(december.joined().compactMap { $0 }.count == 31)
        // August 2027 starts on a Sunday, so there is no gap.
        #expect(opened("2027-08-02").weeks(of: "2027-08")[0][0]?.date == "2027-08-01")
        #expect(opened("2027-03-02").weeks(of: "2027-02").joined().compactMap { $0 }.count == 28)
    }

    @Test func calendarTurnsBackOnlyToTheFirstDevotional() {
        #expect(opened("2027-02-01", "2027-02-01", "2026-12-18").firstMonth == "2026-12")
        #expect(opened("2027-02-01").firstMonth == "2027-02")
    }
}

struct ReaderStateTests {
    @Test func opensAPastDevotional() throws {
        guard case .ready(let devotional) = try ReaderModel.state(for: "2026-12-18", today: "2026-12-24", in: library()) else {
            Issue.record("Dec 18 should open")
            return
        }
        #expect(devotional.date == "2026-12-18")
    }

    @Test func neverOpensALaterDevotional() throws {
        #expect(try ReaderModel.state(for: "2026-12-28", today: "2026-12-24", in: library()) == .failed)
    }
}
