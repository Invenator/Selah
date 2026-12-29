import Observation
import OSLog

enum ReaderState: Equatable, Sendable {
    case loading
    case ready(Devotional)
    case failed
}

// One past devotional. Each open page has its own, so a page never shows another day's.
@MainActor
@Observable
final class ReaderModel {
    let date: String
    private(set) var state = ReaderState.loading

    init(date: String) {
        self.date = date
    }

    // Runs when the page opens and after a sync brings something, in case this day was corrected.
    // The page stays up while it checks, and also when it can't be read again.
    func load() async {
        let fresh = await Self.load(date, today: Day.today())
        if case .ready = state, fresh == .failed { return }
        if fresh != state { state = fresh }
    }

    private nonisolated static func load(_ date: String, today: String) async -> ReaderState {
        do {
            return try await SelahLibrary.shared.use { library in
                try state(for: date, today: today, in: library)
            }
        } catch {
            Logger(subsystem: "org.godsembassy.selah", category: "reader")
                .error("Couldn't open the devotional for \(date): \(error)")
            return .failed
        }
    }

    // The core gives nothing for a day that hasn't opened.
    nonisolated static func state(
        for date: String, today: String, in library: DevotionalLibraryProtocol
    ) throws -> ReaderState {
        try library.devotional(date: date, today: today).map(ReaderState.ready) ?? .failed
    }
}
