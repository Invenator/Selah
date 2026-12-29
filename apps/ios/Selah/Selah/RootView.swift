import SwiftUI

enum Tab {
    case today, past, settings
}

// The whole app: a page for each tab, with the Reader on top when a day is open.
// Each tab keeps its own place while another one shows.
struct RootView: View {
    let today: TodayModel
    let past: PastModel
    let settings: SettingsModel
    let alerts: AlertsModel

    @State private var tab = Tab.today
    // The dates open in the Reader, one list per tab.
    @State private var todayPath: [String] = []
    @State private var pastPath: [String] = []
    @State private var sheet: Sheet?

    var body: some View {
        if !settings.ready {
            Palette.background.ignoresSafeArea() // a moment, so the welcome never flashes by
        } else if settings.settings?.welcomed == false {
            FirstOpenScreen(
                partOfDay: today.partOfDay,
                explainsAlerts: !alerts.asked,
                onAllowAlerts: { _ = await alerts.askPermission() },
                onDone: { withAnimation(.easeOut(duration: 0.25)) { changeAlerts { $0.welcomed = true } } }
            )
        } else {
            tabs // also when the settings couldn't be read, so nothing stops the reading
        }
    }

    private var tabs: some View {
        TabView(selection: $tab) {
            NavigationStack(path: $todayPath) {
                TodayScreen(
                    model: today,
                    opened: past.opened,
                    textSize: settings.textSize,
                    onOpenDay: open,
                    onOpenCalendar: { sheet = .calendar },
                    onOpenText: openText,
                    onShare: share,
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
                    onOpenCalendar: { sheet = .calendar }
                )
                .navigationDestination(for: String.self, destination: reader)
            }
            .tabItem { Label("Past", image: tab == .past ? .pastTabChosen : .pastTab) }
            .tag(Tab.past)

            NavigationStack {
                SettingsScreen(
                    settings: settings.settings,
                    alertsAllowed: alerts.allowed,
                    alertsRefused: alerts.refused,
                    onOpenText: { sheet = .text },
                    onAlert: switchAlert,
                    onReminderTime: { time in changeAlerts { $0.reminderTime = time } }
                )
            }
            .tabItem { Label("Settings", image: tab == .settings ? .settingsTabChosen : .settingsTab) }
            .tag(Tab.settings)
        }
        .tint(Palette.accent)
        .sheet(item: $sheet) { sheet in
            switch sheet {
            case .calendar:
                if let opened = past.opened { CalendarSheet(opened: opened, onPick: open) }
            case .share(let date):
                ShareSheet(date: date)
            case .text:
                if let saved = settings.settings { TextSheet(settings: saved, onChange: settings.change) }
            }
        }
        // A new day starts on its own page, not in the devotional left open yesterday.
        .onChange(of: today.state.date) { old, _ in
            if old != nil { todayPath = [] }
        }
        .onChange(of: alerts.taps) {
            sheet = nil
            todayPath = []
            tab = .today
        }
    }

    private func reader(_ date: String) -> some View {
        ReaderScreen(date: date, textSize: settings.textSize, onOpenText: openText, onShare: share)
    }

    // Turning one on needs permission first. Without it the switch stays off.
    private func switchAlert(_ kind: AlertKind, _ on: Bool) {
        Task {
            let hadPermission = alerts.allowed
            if on, await !alerts.askPermission() { return }
            changeAlerts { $0.turn(kind, on: on, hadPermission: hadPermission) }
        }
    }

    // The alerts are worked out from what is saved, so save first.
    private func changeAlerts(_ edit: @escaping @Sendable (inout Settings) -> Void) {
        settings.change(edit)
        Task {
            await settings.saved()
            alerts.refresh()
        }
    }

    private func share(_ date: String) {
        sheet = .share(date)
    }

    private var openText: (() -> Void)? {
        settings.settings == nil ? nil : { sheet = .text }
    }

    private func open(_ date: String) {
        sheet = nil
        switch tab {
        // On Today, today's devotional is already the page itself.
        case .today: todayPath = date == past.opened?.today ? [] : [date]
        case .past: pastPath = [date]
        case .settings: break // nothing opens a day from Settings
        }
    }
}

private enum Sheet: Identifiable, Hashable {
    case calendar, text
    case share(String) // the date of the devotional to send

    var id: Self { self }
}
