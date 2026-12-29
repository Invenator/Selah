import SwiftUI

@main
struct SelahApp: App {
    @State private var today = TodayModel()
    @State private var past = PastModel()
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            RootView(today: today, past: past)
                .preferredColorScheme(today.settings?.appearance.colorScheme)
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
    }
}

private extension Appearance {
    // Light and Dark win over the iPhone's own setting. System follows it.
    var colorScheme: ColorScheme? {
        switch self {
        case .system: nil
        case .light: .light
        case .dark: .dark
        }
    }
}
