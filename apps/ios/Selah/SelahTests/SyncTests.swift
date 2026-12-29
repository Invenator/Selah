import Foundation
import Testing
@testable import Selah

@MainActor
struct SyncTests {
    private let server = URL(string: "https://example.invalid")!

    // Waits for the sync under way to finish.
    private func finish(_ sync: SyncModel, until status: SyncStatus) async throws {
        for _ in 0..<200 where sync.status != status { try await Task.sleep(for: .milliseconds(10)) }
        #expect(sync.status == status)
    }

    @Test func asksAgainOnlyAfter15Minutes() {
        let now = ContinuousClock.now
        #expect(SyncModel.isDue(lastWorked: nil, now: now))
        #expect(!SyncModel.isDue(lastWorked: now - .seconds(14 * 60), now: now))
        #expect(SyncModel.isDue(lastWorked: now - .seconds(15 * 60), now: now))
    }

    @Test func reloadsThePagesBeforeItCountsAsDone() async throws {
        let sync = SyncModel(server: server) { _ in 1 }
        var statusWhileReloading: SyncStatus?
        sync.run { statusWhileReloading = sync.status }
        try await finish(sync, until: .done)
        #expect(statusWhileReloading == .checking)
    }

    @Test func leavesThePagesAloneWhenNothingIsNew() async throws {
        let sync = SyncModel(server: server) { _ in 0 }
        sync.run { Issue.record("Nothing arrived, so nothing should reload") }
        try await finish(sync, until: .done)
    }

    @Test func aFailureCanBeTriedAgainAtOnce() async throws {
        let calls = Calls()
        let sync = SyncModel(server: server) { _ in
            if await calls.next() == 1 { throw URLError(.notConnectedToInternet) }
            return 0
        }
        sync.run {}
        try await finish(sync, until: .failed)
        sync.run(byHand: true) {}
        #expect(sync.status == .checking)
        try await finish(sync, until: .done)
        sync.run {} // just synced, so it doesn't ask again
        try await Task.sleep(for: .milliseconds(50))
        #expect(await calls.count == 2)
    }

    // The first check fails, but the connection is back by then.
    @Test(arguments: [true, false])
    func onlyTryAgainCountsRightAfterACheckBegins(byHand: Bool) async throws {
        let calls = Calls()
        let sync = SyncModel(server: server) { _ in
            let call = await calls.next()
            try await Task.sleep(for: .milliseconds(50))
            if call == 1 { throw URLError(.networkConnectionLost) }
            return 1
        }
        sync.run {}
        while await calls.count == 0 { try await Task.sleep(for: .milliseconds(5)) }
        sync.run(byHand: byHand) {}
        try await finish(sync, until: byHand ? .done : .failed)
        #expect(await calls.count == (byHand ? 2 : 1))
        #expect(sync.arrivals == (byHand ? 1 : 0))
    }

    @Test func withoutAnAddressItNeverAsks() async throws {
        let sync = SyncModel(server: nil) { _ in
            Issue.record("There is no server to ask")
            return 0
        }
        sync.run(byHand: true) {}
        #expect(sync.status == .done)
    }

    @Test func todayOnlyMentionsTheSyncWhenThereIsNothingToRead() throws {
        let ready = try TodayModel.state(for: "2026-12-24", in: library())
        let empty = TodayState.empty(date: "2026-12-25", yesterday: "2026-12-24")
        for status in [SyncStatus.checking, .done, .failed] {
            #expect(TodayModel.shown(ready, while: status) == ready)
        }
        #expect(TodayModel.shown(empty, while: .checking) == .loading)
        #expect(TodayModel.shown(empty, while: .done) == empty)
        #expect(TodayModel.shown(empty, while: .failed) == .failed(date: "2026-12-25"))
    }
}

private actor Calls {
    private(set) var count = 0

    func next() -> Int {
        count += 1
        return count
    }
}
