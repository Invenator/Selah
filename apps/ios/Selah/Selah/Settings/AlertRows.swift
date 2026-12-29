import SwiftUI

// The Alerts part of Settings: the daily alert, the personal reminder and its time.
struct AlertRows: View {
    let settings: Settings
    // Without permission both switches show off, whatever is saved.
    let allowed: Bool
    let refused: Bool
    // Returns whether the alert is on afterwards.
    let onSwitch: (AlertKind, Bool) async -> Bool
    let onTime: (Date) -> Void

    @State private var choosingTime = false

    var body: some View {
        let reminderOn = settings.reminder && allowed
        SettingsGroup(title: "Alerts") {
            SwitchRow(label: "Daily alert", symbol: "bell", on: settings.dailyAlert && allowed) {
                await onSwitch(.daily, $0)
            }
            RowLine()
            SwitchRow(label: "Personal reminder", symbol: "alarm", on: reminderOn) {
                choosingTime = await onSwitch(.reminder, $0) // turning it on goes straight to picking a time
                return choosingTime
            }
            if reminderOn {
                RowLine()
                TimeRow(time: settings.reminderTime, choosing: choosingTime) {
                    withAnimation(.easeOut(duration: 0.2)) { choosingTime.toggle() }
                }
                if choosingTime {
                    DatePicker(
                        "Reminder time",
                        selection: Binding(get: { settings.reminderTime }, set: onTime),
                        displayedComponents: .hourAndMinute
                    )
                    .datePickerStyle(.wheel)
                    .labelsHidden()
                    .frame(maxWidth: .infinity)
                    .padding(.horizontal, 16)
                    .padding(.bottom, 14)
                }
            }
        }
        Text("The daily alert tells you at 5:30 AM that today's devotional is ready. The reminder comes every day at the time you pick.")
            .typeStyle(.note)
            .foregroundStyle(Palette.muted)
            .padding(.horizontal, 4)
            .padding(.top, 8)
        if refused { RefusedNote().padding(.top, 10) }
    }
}

private struct SwitchRow: View {
    let label: LocalizedStringKey
    let symbol: String
    let on: Bool
    // Returns where the switch should end up.
    let onChange: (Bool) async -> Bool

    // What the switch shows. It moves with the tap, then back if permission is refused.
    @State private var shown = false

    var body: some View {
        HStack(spacing: 14) {
            RowIcon { Image(systemName: symbol) }.accessibilityHidden(true)
            Toggle(isOn: $shown) {
                Text(label).typeStyle(.dayNumber).foregroundStyle(Palette.text)
            }
            .tint(Palette.accent)
        }
        .onChange(of: on, initial: true) { shown = on }
        .onChange(of: shown) { _, wanted in
            guard wanted != on else { return }
            Task {
                let result = await onChange(wanted)
                if result != wanted { shown = result }
            }
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .frame(minHeight: 56)
    }
}

// Shows the time and opens the wheel. The sun or moon tells morning from evening.
private struct TimeRow: View {
    let time: Date
    let choosing: Bool
    let onTap: () -> Void

    var body: some View {
        let morning = Calendar.current.component(.hour, from: time) < 12
        Button(action: onTap) {
            HStack(spacing: 14) {
                RowIcon(
                    tint: morning ? Palette.sunGold.opacity(0.28) : Palette.moonTint,
                    ink: morning ? Palette.sunInk : Palette.moonInk
                ) {
                    Image(systemName: morning ? "sun.max.fill" : "moon.fill")
                }
                .accessibilityHidden(true)
                ViewThatFits(in: .horizontal) {
                    HStack(spacing: 12) {
                        label
                        Spacer(minLength: 0)
                        value
                    }
                    VStack(alignment: .leading, spacing: 4) {
                        label
                        value
                    }
                    .frame(maxWidth: .infinity, alignment: .leading)
                }
            }
            .padding(.horizontal, 16)
            .padding(.vertical, 8)
            .frame(minHeight: 56)
            .contentShape(.rect)
        }
        .accessibilityElement(children: .combine)
        .accessibilityHint(choosing ? "Closes the time wheel" : "Opens the time wheel")
    }

    private var label: some View {
        Text("Time").typeStyle(.dayNumber).foregroundStyle(Palette.text)
    }

    private var value: some View {
        Text(time, format: .dateTime.hour().minute())
            .typeStyle(.button)
            .lineLimit(1)
            .foregroundStyle(choosing ? Palette.accent : Palette.text)
            .padding(.horizontal, 12)
            .padding(.vertical, 6)
            .background(Palette.track, in: .capsule)
    }
}

// Shown when someone turns an alert on but iOS isn't allowed to show it.
private struct RefusedNote: View {
    @Environment(\.openURL) private var openURL

    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            Text("Notifications are off for Selah, so alerts stay off. To turn them on, open iPhone Settings, then Notifications, then Selah.")
                .typeStyle(.note)
                .foregroundStyle(Palette.text)
            Button {
                if let url = URL(string: UIApplication.openNotificationSettingsURLString) { openURL(url) }
            } label: {
                Text("Open Settings")
                    .typeStyle(.label)
                    .foregroundStyle(Palette.accent)
                    .frame(minHeight: 44)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
        }
        .padding(.horizontal, 16)
        .padding(.top, 12)
        .frame(maxWidth: .infinity, alignment: .leading)
        .background(Palette.verseCard, in: .rect(cornerRadius: 20))
    }
}
