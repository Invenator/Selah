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

    private func dates(_ now: String, _ zone: TimeZone, sent: Set<String> = []) throws -> [String] {
        try DailyAlert.plan(at: moment(now), in: zone, sent: sent, library: library()).map(\.date)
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
            at: moment("2026-12-24T01:00:00Z"), in: toronto, sent: [], library: library
        ).isEmpty)
    }

    @Test func flyingWestDoesNotRepeatAnAlert() throws {
        // It arrived at 5:30 in Toronto. In Los Angeles it is now 3 AM on the same date.
        let now = moment("2026-12-28T11:00:00Z")
        let scheduled = ["2026-12-28": moment("2026-12-28T10:30:00Z"), "2026-12-29": moment("2026-12-29T10:30:00Z")]
        let sent = DailyAlert.sent(scheduled, waiting: [DailyAlert.id("2026-12-29")], now: now)
        #expect(Set(sent.keys) == ["2026-12-28"])
        #expect(try dates("2026-12-28T11:00:00Z", losAngeles, sent: Set(sent.keys)) == ["2026-12-29"])
    }

    @Test func flyingWestBeforeItArrivesKeepsTheAlert() {
        let scheduled = ["2026-12-28": moment("2026-12-28T10:30:00Z")]
        let sent = DailyAlert.sent(
            scheduled, waiting: [DailyAlert.id("2026-12-28")], now: moment("2026-12-28T11:00:00Z")
        )
        #expect(sent.isEmpty)
    }

    @Test func goesOffAtHalfPastFiveWithNoFixedTimeZone() {
        let when = DailyAlert.trigger(AlertTime(date: "2027-01-08", hour: 5, minute: 30)).dateComponents
        #expect([when.year, when.month, when.day, when.hour, when.minute] == [2027, 1, 8, 5, 30])
        #expect(when.timeZone == nil)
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
