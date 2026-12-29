import Testing
@testable import Selah

struct SettingsTests {
    @Test func changingOneSettingKeepsTheOthers() throws {
        let library = try library()
        try SettingsModel.save({ $0.reminder = true; $0.reminderHour = 6 }, in: library)
        try SettingsModel.save({ $0.textSize = 4 }, in: library)
        try SettingsModel.save({ $0.appearance = .dark }, in: library)
        let saved = try library.settings()
        #expect(saved.textSize == 4)
        #expect(saved.appearance == .dark)
        #expect(saved.reminder)
        #expect(saved.reminderHour == 6)
    }

    @Test func everyTextSizeHasAName() {
        #expect(TextSize.name(0) == "Extra small")
        #expect(TextSize.name(2) == "Medium")
        #expect(TextSize.name(4) == "Extra large")
    }
}
