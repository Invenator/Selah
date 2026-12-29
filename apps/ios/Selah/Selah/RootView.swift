import SwiftUI

enum Tab {
    case today, past
}

// The whole app: a page for each tab, with the Reader on top when a day is open.
// Each tab keeps its own place while another one shows.
struct RootView: View {
    let today: TodayModel
    let past: PastModel

    @State private var tab = Tab.today
    // The dates open in the Reader, one list per tab.
    @State private var todayPath: [String] = []
    @State private var pastPath: [String] = []
    @State private var choosingDate = false

    var body: some View {
        TabView(selection: $tab) {
            NavigationStack(path: $todayPath) {
                TodayScreen(
                    model: today,
                    opened: past.opened,
                    onOpenDay: open,
                    onOpenCalendar: { choosingDate = true },
                    onReadPast: { tab = .past }
                )
                .navigationDestination(for: String.self, destination: reader)
            }
            .tabItem { Label("Today", image: tab == .today ? .todayTabChosen : .todayTab) }
            .tag(Tab.today)

            NavigationStack(path: $pastPath) {
                PastScreen(
                    state: past.state,
                    onRetry: past.retry,
                    onOpenDay: open,
                    onOpenCalendar: { choosingDate = true }
                )
                .navigationDestination(for: String.self, destination: reader)
            }
            .tabItem { Label("Past", image: tab == .past ? .pastTabChosen : .pastTab) }
            .tag(Tab.past)
        }
        .tint(Palette.accent)
        .sheet(isPresented: $choosingDate) {
            if let opened = past.opened { CalendarSheet(opened: opened, onPick: open) }
        }
        // A new day starts on its own page, not in the devotional left open yesterday.
        .onChange(of: today.state.date) { old, _ in
            if old != nil { todayPath = [] }
        }
    }

    private func reader(_ date: String) -> some View {
        ReaderScreen(date: date, textSize: today.textSize)
    }

    private func open(_ date: String) {
        choosingDate = false
        switch tab {
        // On Today, today's devotional is already the page itself.
        case .today: todayPath = date == past.opened?.today ? [] : [date]
        case .past: pastPath = [date]
        }
    }
}
