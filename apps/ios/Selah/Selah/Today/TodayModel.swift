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
    private(set) var partOfDay = PartOfDay.now

    private var saved = TodayState.loading // what is on the phone
    private var loading: Task<Void, Never>?
    private let sync: SyncModel

    init(sync: SyncModel) {
        self.sync = sync
    }

    var state: TodayState { Self.shown(saved, while: sync.status) }

    // Runs every time the app comes to the front and at midnight, so a new day shows its
    // own devotional. The current page stays up while it checks.
    func refresh() {
        loading?.cancel()
        loading = Task {
            let fresh = await Self.load(Day.today())
            guard !Task.isCancelled else { return }
            partOfDay = .now
            if fresh != saved { saved = fresh }
        }
    }

    // Waits until the page shows what is saved now.
    func reload() async {
        refresh()
        await loading?.value
    }

    func retry() {
        saved = .loading
        refresh()
    }

    // With something to read, a sync never shows. Without it, the first check may still bring
    // today's devotional, so it is too early to say it isn't here.
    nonisolated static func shown(_ saved: TodayState, while sync: SyncStatus) -> TodayState {
        guard case .empty(let date, _) = saved else { return saved }
        return switch sync {
        case .checking: .loading
        case .done: saved
        case .failed: .failed(date: date)
        }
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
