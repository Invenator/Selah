import Observation
import OSLog

// The one copy of the settings that every page shares, so a change shows everywhere at once.
@MainActor
@Observable
final class SettingsModel {
    // Nil until they are read, or when they couldn't be. Pages then use the usual look.
    private(set) var settings: Settings?
    // True once reading them has been tried, whether or not it worked.
    private(set) var ready = false

    private var saving: Task<Void, Never>?

    // Medium until the settings have been read.
    var textSize: Int { Int(settings?.textSize ?? 2) }

    // Only this app changes the settings, so reading them once is enough.
    func load() {
        if settings == nil { Task { await read() } }
    }

    // Shows the change straight away, then saves it. Quick taps are saved in the order they were made.
    func change(_ edit: @escaping @Sendable (inout Settings) -> Void) {
        guard var shown = settings else { return }
        edit(&shown)
        settings = shown
        saving = Task { [earlier = saving] in
            await earlier?.value
            do {
                try await SelahLibrary.shared.use { try Self.save(edit, in: $0) }
            } catch {
                Self.log.error("Couldn't save the settings: \(error)")
                await read() // back to what is really saved
            }
        }
    }

    // Waits until the latest change is saved.
    func saved() async {
        await saving?.value
    }

    // Starts from what is saved now, so changing one setting never undoes another.
    nonisolated static func save(_ edit: (inout Settings) -> Void, in library: DevotionalLibraryProtocol) throws {
        var saved = try library.settings()
        edit(&saved)
        try library.saveSettings(settings: saved)
    }

    private func read() async {
        do {
            settings = try await SelahLibrary.shared.use { try $0.settings() }
        } catch {
            Self.log.error("Couldn't read the settings: \(error)")
        }
        ready = true
    }

    private nonisolated static let log = Logger(subsystem: "org.godsembassy.selah", category: "settings")
}
