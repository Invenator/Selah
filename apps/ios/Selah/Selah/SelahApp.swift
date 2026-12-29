import SwiftUI

@main
struct SelahApp: App {
    @State private var today = TodayModel()
    @State private var past = PastModel()
    @State private var settings = SettingsModel()
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            RootView(today: today, past: past, settings: settings)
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
        settings.settings?.appearance.apply() // a new window starts without it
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
