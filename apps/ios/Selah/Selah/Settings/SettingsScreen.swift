import SwiftUI

// Reading, Alerts and About.
struct SettingsScreen: View {
    // Nil when they couldn't be read, and then there is nothing to change.
    let settings: Settings?
    let alertsAllowed: Bool
    let alertsRefused: Bool
    let onOpenText: () -> Void
    let onAlert: (AlertKind, Bool) async -> Bool
    let onReminderTime: (Date) -> Void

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
                    AlertRows(
                        settings: settings,
                        allowed: alertsAllowed,
                        refused: alertsRefused,
                        onSwitch: onAlert,
                        onTime: onReminderTime
                    )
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

struct SettingsGroup<Rows: View>: View {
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

struct RowIcon<Picture: View>: View {
    var tint = Palette.accentTint
    var ink = Palette.accent
    @ViewBuilder let picture: Picture

    var body: some View {
        picture
            .font(.system(size: 17, weight: .medium))
            .foregroundStyle(ink)
            .dynamicTypeSize(.large) // the circle stays one size, so what is in it does too
            .frame(width: 32, height: 32)
            .background(tint, in: .circle)
    }
}

// Starts under the label, not under the icon.
struct RowLine: View {
    var body: some View {
        Rectangle().fill(Palette.hairline).frame(height: 1).padding(.leading, 62)
    }
}
