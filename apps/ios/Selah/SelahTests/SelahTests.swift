import CoreText
import Foundation
import Testing
@testable import Selah

struct DayInfoTests {
    @Test(arguments: [
        (0, PartOfDay.morning), (11, .morning), (12, .afternoon), (16, .afternoon), (17, .evening), (23, .evening),
    ])
    func partOfDayFollowsTheHour(hour: Int, expected: PartOfDay) {
        #expect(PartOfDay(hour: hour) == expected)
    }

    @Test func writesTheDateInWords() {
        #expect(Day.written("2026-12-24") == "Thursday, December 24")
    }

    @Test func yesterdayCrossesMonthsAndYears() {
        #expect(Day.before("2027-01-01") == "2026-12-31")
        #expect(Day.before("2027-03-01") == "2027-02-28")
        #expect(Day.before("not a date") == nil)
    }
}

// These use the real Rust core with an empty folder, so it holds only the backup set.
struct TodayStateTests {
    private func library() throws -> DevotionalLibrary {
        let folder = FileManager.default.temporaryDirectory.appending(path: UUID().uuidString)
        try FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        return try DevotionalLibrary.open(folder: folder.path(percentEncoded: false))
    }

    @Test(arguments: ["2026-12-18", "2026-12-24", "2026-12-28"])
    func showsTheDaysDevotional(day: String) throws {
        guard case .ready(let devotional) = try TodayModel.state(for: day, in: library()) else {
            Issue.record("\(day) should have a devotional")
            return
        }
        #expect(devotional.date == day)
    }

    @Test func offersYesterdayWhenItIsSaved() throws {
        guard case .empty(let date, let yesterday) = try TodayModel.state(for: "2026-12-25", in: library()) else {
            Issue.record("Dec 25 should have no devotional")
            return
        }
        #expect(date == "2026-12-25")
        #expect(yesterday?.date == "2026-12-24")
    }

    @Test func promisesNothingWhenYesterdayIsMissingToo() throws {
        #expect(try TodayModel.state(for: "2026-12-26", in: library()) == .empty(date: "2026-12-26", yesterday: nil))
    }

    // Dec 20 has none. Dec 21 is saved but hasn't opened, so nothing may give it away.
    @Test func neverShowsALaterDevotional() throws {
        #expect(try TodayModel.state(for: "2026-12-20", in: library()) == .empty(date: "2026-12-20", yesterday: nil))
    }
}

struct TypographyTests {
    @Test func bothFontsAreInTheApp() {
        #expect(CTFontCopyFamilyName(Typeface.fraunces.font(size: 20, weight: 600)) as String == "Fraunces")
        #expect(CTFontCopyFamilyName(Typeface.frauncesItalic.font(size: 20, weight: 400)) as String == "Fraunces")
        #expect(CTFontCopyFamilyName(Typeface.nunitoSans.font(size: 20, weight: 400)) as String == "Nunito Sans")
    }
}
