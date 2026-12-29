import SwiftUI

@main
struct SelahApp: App {
    @State private var sync: SyncModel
    @State private var today: TodayModel
    @State private var past = PastModel()
    @State private var settings = SettingsModel()
    // Made as the app starts, so iOS can tell it about a tapped alert.
    private let alerts = AlertsModel.shared
    @Environment(\.scenePhase) private var scenePhase

    init() {
        let sync = SyncModel()
        _sync = State(initialValue: sync)
        _today = State(initialValue: TodayModel(sync: sync))
    }

    var body: some Scene {
        WindowGroup {
            RootView(
                today: today, past: past, settings: settings, alerts: alerts, sync: sync,
                onRetryToday: retryToday
            )
                .onChange(of: settings.settings?.appearance) { _, chosen in chosen?.apply() }
                .task { refresh() }
                .onChange(of: scenePhase) {
                    if scenePhase == .active { refresh() }
                }
                // Sent at midnight and when the time zone changes, while the app is open.
                .onReceive(NotificationCenter.default.publisher(
                    for: UIApplication.significantTimeChangeNotification
                )) { _ in refresh() }
        }
    }

    private func refresh() {
        today.refresh()
        past.refresh()
        settings.load()
        alerts.refresh()
        settings.settings?.appearance.apply() // a new window starts without it
        sync.run(onNew: showNew)
    }

    private func retryToday() {
        today.retry()
        sync.run(byHand: true, onNew: showNew)
    }

    // The alerts are worked out from the saved days, so new days need new alerts.
    private func showNew() async {
        past.refresh()
        alerts.refresh()
        await today.reload()
    }
}

private extension Appearance {
    // Dawn and Dusk win over the iPhone's own setting. System follows it. This is set on the
    // window because SwiftUI's preferredColorScheme leaves an open sheet dark when going back
    // to System.
    @MainActor
    func apply() {
        let style: UIUserInterfaceStyle = switch self {
        case .system: .unspecified
        case .light: .light
        case .dark: .dark
        }
        for case let scene as UIWindowScene in UIApplication.shared.connectedScenes {
            scene.windows.forEach { $0.overrideUserInterfaceStyle = style }
        }
    }
}
