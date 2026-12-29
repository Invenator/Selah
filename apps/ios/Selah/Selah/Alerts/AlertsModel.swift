import Observation
import OSLog
import UserNotifications

// Asks for permission and keeps the iPhone's waiting alerts up to date.
@MainActor
@Observable
final class AlertsModel: NSObject {
    static let shared = AlertsModel()

    // False until iOS says the user has allowed notifications.
    private(set) var allowed = false
    // False until the user has answered iOS's question, either way.
    private(set) var asked = false
    // True after someone turns an alert on while iOS is refusing them.
    private(set) var refused = false
    // Goes up each time an alert is tapped, so the app can go to Today.
    private(set) var taps = 0

    private var updating: Task<Void, Never>?
    private let center = UNUserNotificationCenter.current()

    private override init() {
        super.init()
        center.delegate = self
    }

    // Safe to call often. Updates run one after another so they can't undo each other.
    func refresh() {
        updating = Task { [earlier = updating] in
            await earlier?.value
            await update()
        }
    }

    // iOS shows its question only the first time. After that it answers by itself.
    // Call refresh() afterwards, once the choice is saved.
    func askPermission() async -> Bool {
        do {
            allowed = try await center.requestAuthorization(options: [.alert, .sound])
        } catch {
            Self.log.error("Couldn't ask to send alerts: \(error)")
            allowed = false
        }
        asked = true
        refused = !allowed
        return allowed
    }

    private func update() async {
        let status = await center.notificationSettings().authorizationStatus
        asked = status != .notDetermined
        switch status {
        case .authorized, .provisional, .ephemeral: allowed = true
        default: allowed = false
        }
        guard allowed else { return }
        refused = false
        do {
            let waiting = Set(await center.pendingNotificationRequests().map(\.identifier))
            let now = Date.now
            let delivered = Set(await center.deliveredNotifications().map(\.request.identifier))
            let (planned, settings) = try await SelahLibrary.shared.use {
                (try DailyAlert.plan(at: now, in: .current, library: $0), try $0.settings())
            }
            var scheduled = DailyAlert.sent(
                Self.scheduled, waiting: waiting, delivered: delivered,
                planned: Set(planned.map(\.date)), today: Day.text(now, in: .current), now: now
            )
            let alerts = planned.filter { scheduled[$0.date] == nil }
            if settings.reminder {
                try await center.add(Reminder.request(hour: settings.reminderHour, minute: settings.reminderMinute))
            } else {
                center.removePendingNotificationRequests(withIdentifiers: [Reminder.id])
            }
            let wanted = Set(alerts.map { DailyAlert.id($0.date) })
            center.removePendingNotificationRequests(
                withIdentifiers: waiting.filter { DailyAlert.isDaily($0) && !wanted.contains($0) }
            )
            // Adding one with the same id replaces it.
            for alert in alerts {
                let request = DailyAlert.request(alert)
                try await center.add(request)
                scheduled[alert.date] = (request.trigger as? UNCalendarNotificationTrigger)?.nextTriggerDate()
            }
            // A few days is long enough to remember: time zones are about a day apart at most.
            Self.scheduled = scheduled.filter { $0.value > now.addingTimeInterval(-3 * 24 * 60 * 60) }
        } catch {
            Self.log.error("Couldn't set the alerts: \(error)")
        }
    }

    // When each alert was due, by date. A note about this iPhone's own alerts, not app data.
    private static var scheduled: [String: Date] {
        get { UserDefaults.standard.dictionary(forKey: "scheduledAlerts") as? [String: Date] ?? [:] }
        set { UserDefaults.standard.set(newValue, forKey: "scheduledAlerts") }
    }

    private nonisolated static let log = Logger(subsystem: "org.godsembassy.selah", category: "alerts")
}

extension AlertsModel: UNUserNotificationCenterDelegate {
    // Without this, iOS hides alerts that arrive while the app is open.
    nonisolated func userNotificationCenter(
        _ center: UNUserNotificationCenter,
        willPresent notification: UNNotification,
        withCompletionHandler completionHandler: @escaping (UNNotificationPresentationOptions) -> Void
    ) {
        completionHandler([.banner, .list, .sound])
    }

    nonisolated func userNotificationCenter(
        _ center: UNUserNotificationCenter,
        didReceive response: UNNotificationResponse,
        withCompletionHandler completionHandler: @escaping () -> Void
    ) {
        if response.actionIdentifier == UNNotificationDefaultActionIdentifier {
            Task { @MainActor in self.taps += 1 }
        }
        completionHandler()
    }
}
