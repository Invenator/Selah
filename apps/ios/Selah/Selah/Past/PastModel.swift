import Observation
import OSLog

enum PastState: Equatable, Sendable {
    case loading
    case ready(OpenedDays)
    case failed
}

// Holds the opened devotionals for the Past list, the week strip and the calendar.
@MainActor
@Observable
final class PastModel {
    private(set) var state = PastState.loading

    private var loading: Task<Void, Never>?

    var opened: OpenedDays? {
        if case .ready(let opened) = state { opened } else { nil }
    }

    // Runs every time the app comes to the front and at midnight, so a new day joins the list.
    func refresh() {
        loading?.cancel()
        loading = Task {
            let fresh = await Self.load(Day.today())
            if !Task.isCancelled, fresh != state { state = fresh }
        }
    }

    func retry() {
        state = .loading
        refresh()
    }

    private nonisolated static func load(_ today: String) async -> PastState {
        do {
            return try await SelahLibrary.shared.use { library in
                .ready(OpenedDays(today: today, devotionals: try library.past(today: today)))
            }
        } catch {
            Logger(subsystem: "org.godsembassy.selah", category: "past")
                .error("Couldn't load past devotionals: \(error)")
            return .failed
        }
    }
}
