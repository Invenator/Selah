import SwiftUI

// Reading, Alerts and About.
struct SettingsScreen: View {
    // Nil when they couldn't be read, and then there is nothing to change.
    let settings: Settings?
    let alertsAllowed: Bool
    let alertsRefused: Bool
    let onOpenText: () -> Void
    let onDailyAlert: (Bool) -> Void

    var body: some View {
        BarPage(title: "Settings") { edges in
            VStack(alignment: .leading, spacing: 0) {
                Text("Settings")
                    .typeStyle(.pageTitle)
                    .foregroundStyle(Palette.text)
                    .accessibilityAddTraits(.isHeader)
                if let settings {
                    SettingsGroup(title: "Reading") {
                        Button(action: onOpenText) {
                            SettingRow(label: "Text size", value: TextSize.name(settings.textSize), opens: true) {
                                RowIcon { Text(verbatim: "Aa").typeStyle(.iconLetters) }
                            }
                        }
                        RowLine()
                        Button(action: onOpenText) {
                            SettingRow(label: "Appearance", value: settings.appearance.name, opens: true) {
                                RowIcon { Image(systemName: "circle.lefthalf.filled") }
                            }
                        }
                    }
                    SettingsGroup(title: "Alerts") {
                        SwitchRow(
                            label: "Daily alert",
                            symbol: "bell",
                            on: settings.dailyAlert && alertsAllowed,
                            onChange: onDailyAlert
                        )
                    }
                    Text("The daily alert tells you at 5:30 AM that today's devotional is ready.")
                        .typeStyle(.note)
                        .foregroundStyle(Palette.muted)
                        .padding(.horizontal, 4)
                        .padding(.top, 8)
                    if alertsRefused { RefusedNote().padding(.top, 10) }
                }
                SettingsGroup(title: "About") {
                    SettingRow(label: "Church", value: "God's Embassy") {
                        RowIcon(tint: Palette.sunGold.opacity(0.28)) {
                            Circle().fill(Palette.sunGold).frame(width: 12, height: 12)
                                .background { Circle().fill(Palette.sunGold.opacity(0.35)).padding(-3) }
                        }
                    }
                    RowLine()
                    SettingRow(label: "Version", value: "\(Self.version) beta") {
                        RowIcon { Image(systemName: "info.circle") }
                    }
                }
                PageFooter().padding(.top, 12)
            }
            .pageColumn(edges)
        }
        .navigationTitle("Settings")
    }

    private static let version = Bundle.main.infoDictionary?["CFBundleShortVersionString"] as? String ?? ""
}

private struct SettingsGroup<Rows: View>: View {
    let title: LocalizedStringKey
    @ViewBuilder let rows: Rows

    var body: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text(title)
                .typeStyle(.label)
                .foregroundStyle(Palette.muted)
                .accessibilityAddTraits(.isHeader)
                .padding(.leading, 4)
            VStack(spacing: 0) { rows }
                .buttonStyle(.plain)
                .cardBackground()
        }
        .padding(.top, 24)
    }
}

// With large text the value moves to its own line under the label.
private struct SettingRow<Picture: View>: View {
    let label: LocalizedStringKey
    let value: String
    var opens = false
    @ViewBuilder let picture: Picture

    var body: some View {
        HStack(spacing: 14) {
            picture.accessibilityHidden(true)
            ViewThatFits(in: .horizontal) {
                HStack(spacing: 12) {
                    labelText
                    Spacer(minLength: 0)
                    valueText
                }
                .lineLimit(1)
                VStack(alignment: .leading, spacing: 0) {
                    labelText
                    valueText
                }
                .frame(maxWidth: .infinity, alignment: .leading)
            }
            if opens {
                Image(systemName: "chevron.right")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(Palette.outline)
                    .accessibilityHidden(true)
            }
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .frame(minHeight: 56)
        .contentShape(.rect)
        .accessibilityElement(children: .combine)
    }

    private var labelText: some View {
        Text(label).typeStyle(.dayNumber).foregroundStyle(Palette.text)
    }

    private var valueText: some View {
        Text(value).typeStyle(.note).foregroundStyle(Palette.muted)
    }
}

private struct SwitchRow: View {
    let label: LocalizedStringKey
    let symbol: String
    let on: Bool
    let onChange: (Bool) -> Void

    var body: some View {
        HStack(spacing: 14) {
            RowIcon { Image(systemName: symbol) }.accessibilityHidden(true)
            Toggle(isOn: Binding(get: { on }, set: onChange)) {
                Text(label).typeStyle(.dayNumber).foregroundStyle(Palette.text)
            }
            .tint(Palette.accent)
        }
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .frame(minHeight: 56)
    }
}

// Shown when someone turns an alert on but iOS isn't allowed to show it.
private struct RefusedNote: View {
    @Environment(\.openURL) private var openURL

    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            Text("Notifications are off for Selah, so this stays off. To turn it on, open iPhone Settings, then Selah, then Notifications.")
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

private struct RowIcon<Picture: View>: View {
    var tint = Palette.accentTint
    @ViewBuilder let picture: Picture

    var body: some View {
        picture
            .font(.system(size: 17, weight: .medium))
            .foregroundStyle(Palette.accent)
            .dynamicTypeSize(.large) // the circle stays one size, so what is in it does too
            .frame(width: 32, height: 32)
            .background(tint, in: .circle)
    }
}

// Starts under the label, not under the icon.
private struct RowLine: View {
    var body: some View {
        Rectangle().fill(Palette.hairline).frame(height: 1).padding(.leading, 62)
    }
}
