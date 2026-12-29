import Observation
import OSLog

enum SyncStatus: Sendable {
    case checking // the first check since the app started, or one asked for with Try again
    case done
    case failed
}

// Asks the server for new and changed devotionals.
@MainActor
@Observable
final class SyncModel {
    private(set) var status: SyncStatus
    // Goes up each time something arrives, so an open Reader knows to read its page again.
    private(set) var arrivals = 0

    typealias Fetch = @Sendable (URL) async throws -> Int

    private let server: URL?
    private let fetch: Fetch
    private var began: ContinuousClock.Instant? // set while a check is running
    private var askedAgain = false // while one was running
    private var lastWorked: ContinuousClock.Instant?

    init(server: URL? = SyncModel.address, fetch: @escaping Fetch = { try await SelahLibrary.shared.sync(from: $0) }) {
        self.server = server
        self.fetch = fetch
        status = server == nil ? .done : .checking
    }

    // Runs every time the app comes to the front, so it only asks when it is due. `onNew` runs
    // when something arrived, before the status changes, so the pages are ready by then.
    // A quiet check keeps the old status until it knows better.
    func run(byHand: Bool = false, onNew: @escaping @MainActor () async -> Void) {
        guard let server else { return }
        if byHand { status = .checking }
        guard byHand || Self.isDue(lastWorked: lastWorked, now: .now) else { return }
        if let began {
            // Opening the app can ask twice in a moment, and that must not count as asking again.
            if byHand || ContinuousClock.now - began >= .seconds(5) { askedAgain = true }
            return
        }
        began = .now
        Task {
            var failed: Bool
            repeat {
                began = .now
                askedAgain = false
                failed = await !check(server, onNew: onNew)
                // A check that began before the phone slept or lost its signal says nothing about
                // now, so when someone has asked since, ask the server once more.
            } while failed && askedAgain
            status = failed ? .failed : .done
            began = nil
        }
    }

    private func check(_ server: URL, onNew: @MainActor () async -> Void) async -> Bool {
        do {
            if try await fetch(server) > 0 {
                arrivals += 1
                await onNew()
            }
            lastWorked = .now
            return true
        } catch {
            Self.log.error("Couldn't sync: \(error)")
            return false
        }
    }

    // This clock can't be changed in Settings, and it keeps going while the iPhone sleeps.
    nonisolated static func isDue(lastWorked: ContinuousClock.Instant?, now: ContinuousClock.Instant) -> Bool {
        guard let lastWorked else { return true }
        return now - lastWorked >= .seconds(15 * 60)
    }

    // The address is put in the app by apps/ios/build-core.sh. Without one, the app never syncs.
    nonisolated static var address: URL? {
        guard let file = Bundle.main.url(forResource: "api-url", withExtension: "txt"),
              let text = try? String(contentsOf: file, encoding: .utf8) else { return nil }
        return URL(string: text.trimmingCharacters(in: .whitespacesAndNewlines))
    }

    private nonisolated static let log = Logger(subsystem: "org.godsembassy.selah", category: "sync")
}
