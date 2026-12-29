import Observation
import OSLog

// Everything the Today screen can show.
enum TodayState: Equatable, Sendable {
    case loading
    case ready(Devotional)
    // No devotional for today. `yesterday` is its date, or nil when that one isn't saved either.
    case empty(date: String, yesterday: String?)
    case failed(date: String)

    var date: String? {
        switch self {
        case .loading: nil
        case .ready(let devotional): devotional.date
        case .empty(let date, _), .failed(let date): date
        }
    }
}

@MainActor
@Observable
final class TodayModel {
    private(set) var state = TodayState.loading
    private(set) var partOfDay = PartOfDay.now

    private var loading: Task<Void, Never>?

    // Runs every time the app comes to the front and at midnight, so a new day shows its
    // own devotional. The current page stays up while it checks.
    func refresh() {
        loading?.cancel()
        loading = Task {
            let fresh = await Self.load(Day.today())
            guard !Task.isCancelled else { return }
            partOfDay = .now
            if fresh != state { state = fresh }
        }
    }

    func retry() {
        state = .loading
        refresh()
    }

    private nonisolated static func load(_ today: String) async -> TodayState {
        do {
            return try await SelahLibrary.shared.use { try state(for: today, in: $0) }
        } catch {
            Logger(subsystem: "org.godsembassy.selah", category: "today")
                .error("Couldn't load today's devotional: \(error)")
            return .failed(date: today)
        }
    }

    nonisolated static func state(for today: String, in library: DevotionalLibraryProtocol) throws -> TodayState {
        if let devotional = try library.today(today: today) { return .ready(devotional) }
        let yesterday = try Day.before(today).flatMap { try library.devotional(date: $0, today: today) }
        return .empty(date: today, yesterday: yesterday?.date)
    }
}
