import Foundation
import Testing
import UserNotifications
@testable import Selah

struct AlertTests {
    private let toronto = TimeZone(identifier: "America/Toronto")!
    private let losAngeles = TimeZone(identifier: "America/Los_Angeles")!

    private func moment(_ text: String) -> Date {
        try! Date(text, strategy: .iso8601)
    }

    private func dates(_ now: String, _ zone: TimeZone) throws -> [String] {
        try DailyAlert.plan(at: moment(now), in: zone, library: library()).map(\.date)
    }

    // Which of the scheduled alerts count as arrived, at this moment in this time zone.
    private func sent(
        _ scheduled: [String: String], waiting: [String] = [], delivered: [String] = [],
        at now: String, in zone: TimeZone
    ) throws -> Set<String> {
        Set(DailyAlert.sent(
            scheduled.mapValues(moment),
            waiting: Set(waiting.map(DailyAlert.id)),
            delivered: Set(delivered.map(DailyAlert.id)),
            planned: Set(try dates(now, zone)),
            today: Day.text(moment(now), in: zone),
            now: moment(now)
        ).keys)
    }

    // The backup set has Dec 24, then nothing until Dec 28 and 29.
    @Test func alertsOnlyOnDaysWithADevotional() throws {
        #expect(try dates("2026-12-24T10:29:00Z", toronto) == ["2026-12-24", "2026-12-28", "2026-12-29"])
        #expect(try dates("2026-12-24T10:30:00Z", toronto) == ["2026-12-28", "2026-12-29"])
    }

    @Test func usesThePhonesOwnDate() throws {
        // Already Dec 29 in London, still Dec 28 in Toronto.
        #expect(try dates("2026-12-29T04:00:00Z", toronto) == ["2026-12-29"])
        #expect(try dates("2026-12-29T06:00:00Z", TimeZone(identifier: "Europe/London")!) == [])
    }

    @Test func noneWhenSwitchedOff() throws {
        let library = try library()
        try SettingsModel.save({ $0.dailyAlert = false }, in: library)
        #expect(try DailyAlert.plan(
            at: moment("2026-12-24T01:00:00Z"), in: toronto, library: library
        ).isEmpty)
    }

    @Test func flyingWestDoesNotRepeatAnAlert() throws {
        // It arrived at 5:30 in Toronto. In Los Angeles it is now 3 AM on the same date.
        #expect(try sent(
            ["2026-12-28": "2026-12-28T10:30:00Z", "2026-12-29": "2026-12-29T10:30:00Z"],
            waiting: ["2026-12-29"], at: "2026-12-28T11:00:00Z", in: losAngeles
        ) == ["2026-12-28"])
    }

    @Test func flyingWestBeforeItArrivesKeepsTheAlert() throws {
        #expect(try sent(
            ["2026-12-28": "2026-12-28T10:30:00Z"],
            waiting: ["2026-12-28"], at: "2026-12-28T11:00:00Z", in: losAngeles
        ).isEmpty)
    }

    // Set in Chicago, due 11:30 UTC, but it came at 5:30 in Toronto, an hour sooner.
    @Test func crossingEastAndBackDoesNotRepeatAnAlert() throws {
        let scheduled = ["2026-12-28": "2026-12-28T11:30:00Z"]
        #expect(try sent(scheduled, at: "2026-12-28T10:35:00Z", in: toronto) == ["2026-12-28"])
        let chicago = TimeZone(identifier: "America/Chicago")!
        #expect(try sent(
            scheduled, delivered: ["2026-12-28"], at: "2026-12-28T11:10:00Z", in: chicago
        ) == ["2026-12-28"])
    }

    // If iOS drops waiting alerts, later days must be set again, not taken as arrived.
    @Test func alertsThatWentMissingAreSetAgain() throws {
        #expect(try sent(["2026-12-29": "2026-12-29T10:30:00Z"], at: "2026-12-28T12:00:00Z", in: toronto).isEmpty)
    }

    @Test(arguments: [(Calendar.Identifier.gregorian, 2027), (.buddhist, 2570), (.japanese, 9)])
    func goesOffAtHalfPastFiveOnAnyCalendar(calendar: Calendar.Identifier, year: Int) {
        let when = DailyAlert.when(
            AlertTime(date: "2027-01-08", hour: 5, minute: 30), in: Calendar(identifier: calendar)
        )
        #expect([when.year, when.month, when.day, when.hour, when.minute] == [year, 1, 8, 5, 30])
        // Either of these would tie it to one time zone.
        #expect(when.timeZone == nil)
        #expect(when.calendar == nil)
    }

    @Test func saysNothingAboutLaterDays() {
        let content = DailyAlert.request(AlertTime(date: "2027-01-08", hour: 5, minute: 30)).content
        #expect(content.title == "Today's devotional is ready")
        #expect(content.body == "Take a few quiet minutes with God.")
    }
}

struct ReminderTests {
    private func settings(daily: Bool = true, reminder: Bool = false) throws -> Settings {
        var settings = try library().settings()
        (settings.dailyAlert, settings.reminder) = (daily, reminder)
        return settings
    }

    @Test func comesEveryDayAtTheChosenTime() throws {
        let request = Reminder.request(hour: 20, minute: 5)
        let trigger = try #require(request.trigger as? UNCalendarNotificationTrigger)
        #expect(trigger.repeats)
        #expect([trigger.dateComponents.hour, trigger.dateComponents.minute] == [20, 5])
        #expect(trigger.dateComponents.timeZone == nil)
        #expect(!DailyAlert.isDaily(request.identifier))
    }

    @Test func startsOffAtHalfPastSix() throws {
        let fresh = try library().settings()
        #expect(!fresh.reminder)
        #expect([fresh.reminderHour, fresh.reminderMinute] == [6, 30])
    }

    @Test func theFirstSwitchAllowedIsTheOnlyOneOn() throws {
        var one = try settings()
        one.turn(.reminder, on: true, hadPermission: false)
        #expect(one.reminder && !one.dailyAlert)
        var other = try settings()
        other.turn(.daily, on: true, hadPermission: false)
        #expect(other.dailyAlert && !other.reminder)
    }

    @Test func eachSwitchLeavesTheOtherAlone() throws {
        var both = try settings()
        both.turn(.reminder, on: true, hadPermission: true)
        #expect(both.dailyAlert && both.reminder)
        both.turn(.daily, on: false, hadPermission: true)
        #expect(!both.dailyAlert && both.reminder)
    }

    @Test(arguments: [(UInt8(0), UInt8(0)), (6, 30), (12, 0), (23, 59)])
    func theWheelKeepsTheTime(hour: UInt8, minute: UInt8) throws {
        var settings = try settings()
        (settings.reminderHour, settings.reminderMinute) = (hour, minute)
        let shown = settings.reminderTime
        (settings.reminderHour, settings.reminderMinute) = (1, 1)
        settings.reminderTime = shown
        #expect([settings.reminderHour, settings.reminderMinute] == [hour, minute])
    }
}

struct FirstOpenTests {
    @Test func theWelcomeShowsOnce() throws {
        let library = try library()
        #expect(try !library.settings().welcomed)
        try SettingsModel.save({ $0.welcomed = true }, in: library)
        #expect(try library.settings().welcomed)
    }

    // Allowing alerts after the welcome is enough: the daily alert is already saved as on.
    @Test func finishingTheWelcomeLeavesTheDailyAlertOn() throws {
        let library = try library()
        try SettingsModel.save({ $0.welcomed = true }, in: library)
        let saved = try library.settings()
        #expect(saved.dailyAlert && !saved.reminder)
    }
}
