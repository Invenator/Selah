import SwiftUI
import Testing
@testable import Selah

// The same checks as Android's SharePictureTest.
@MainActor
struct SharePictureTests {
    // Far ahead, so every devotional in the backup set is checked, including ones added later.
    private func backupSet() throws -> [Devotional] {
        let library = try library()
        let lastDay = "2099-12-31"
        return try library.past(today: lastDay).compactMap { try library.devotional(date: $0.date, today: lastDay) }
    }

    @Test func everyKeyVerseFits() throws {
        let all = try backupSet()
        #expect(!all.isEmpty)
        for devotional in all {
            #expect(SharePicture.fittingVerseSize(for: devotional) != nil, "\(devotional.date)")
        }
    }

    @Test func longVersesGetSmaller() throws {
        var devotional = try #require(try backupSet().first)
        func size(_ letters: Int) throws -> CGFloat {
            devotional.keyVerse.text = String(repeating: "word ", count: letters / 5)
            return try #require(SharePicture.fittingVerseSize(for: devotional))
        }
        #expect(try size(700) < size(300))
        #expect(try size(300) < size(60))
    }

    @Test func neverSendsACutOffVerse() throws {
        var devotional = try #require(try backupSet().first)
        devotional.keyVerse.text = String(repeating: "word ", count: 2000)
        #expect(SharePicture.draw(devotional) == nil)
    }

    @Test func darkModeAndLargeTextGiveTheSamePicture() throws {
        let devotional = try #require(try backupSet().first)
        func png(_ look: ColorScheme, _ text: DynamicTypeSize) -> Data? {
            let picture = SharePicture(devotional: devotional, verseSize: 14)
                .environment(\.colorScheme, look)
                .environment(\.dynamicTypeSize, text)
            return ImageRenderer(content: picture).uiImage?.pngData()
        }
        let light = try #require(png(.light, .large))
        #expect(light == png(.dark, .accessibility5))
    }

    @Test func theFileIsASquareOf1080() throws {
        let devotional = try #require(try backupSet().first)
        let picture = try #require(SharePicture.draw(devotional))
        #expect(picture.size.width * picture.scale == 1080)
        #expect(picture.size.height * picture.scale == 1080)
    }
}
