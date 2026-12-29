import SwiftUI

// The five text sizes, smallest first, in the same order as ReadingStyles.
enum TextSize {
    static let names = ["Extra small", "Small", "Medium", "Large", "Extra large"]

    static func name(_ size: UInt8) -> String {
        names[min(Int(size), names.count - 1)]
    }
}

extension Appearance {
    static let choices = [Appearance.system, .light, .dark]

    var name: String {
        switch self {
        case .system: "System"
        case .light: "Dawn"
        case .dark: "Dusk"
        }
    }
}

// Text size and light or dark. The page behind changes as you choose.
struct TextSheet: View {
    let settings: Settings
    let onChange: (@escaping @Sendable (inout Settings) -> Void) -> Void

    var body: some View {
        BottomSheet(title: "Text and appearance") {
            heading("Text size").padding(.top, 14)
            HStack(spacing: 6) {
                Text(verbatim: "A").typeStyle(.iconLetters).foregroundStyle(Palette.muted).frame(width: 24)
                HStack(spacing: 2) {
                    ForEach(Array(TextSize.names.enumerated()), id: \.offset) { size, name in
                        SizeChoice(size: size, chosen: Int(settings.textSize) == size) {
                            onChange { $0.textSize = UInt8(size) }
                        }
                        .accessibilityLabel(name)
                    }
                }
                .padding(4)
                .frame(height: 52)
                .background(Palette.track, in: .capsule)
                Text(verbatim: "A").typeStyle(.pageTitle).foregroundStyle(Palette.text).frame(width: 30)
            }
            .dynamicTypeSize(.large) // a picture of the choice, so it stays one size
            .padding(.top, 10)
            Text("The time to go forward does not always look like it…")
                .typeStyle(ReadingStyles(textSize: Int(settings.textSize)).body)
                .foregroundStyle(Palette.text)
                .padding(.top, 14)
            heading("Appearance").padding(.top, 20)
            HStack(spacing: 10) {
                ForEach(Appearance.choices, id: \.self) { appearance in
                    AppearanceChoice(appearance: appearance, chosen: settings.appearance == appearance) {
                        onChange { $0.appearance = appearance }
                    }
                }
            }
            .dynamicTypeSize(...DynamicTypeSize.xxxLarge) // three cards share the width
            .padding(.top, 10)
        }
    }

    private func heading(_ text: LocalizedStringKey) -> some View {
        Text(text)
            .typeStyle(.label)
            .foregroundStyle(Palette.muted)
            .accessibilityAddTraits(.isHeader)
    }
}

// A dot that grows with the size it stands for.
private struct SizeChoice: View {
    let size: Int
    let chosen: Bool
    let onChoose: () -> Void

    var body: some View {
        let dot = CGFloat(8 + size * 2)
        Button(action: onChoose) {
            Circle()
                .fill(chosen ? Palette.accent : Palette.muted)
                .frame(width: dot, height: dot)
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background {
                    if chosen {
                        Capsule().fill(Palette.card).shadow(color: Palette.shadow.opacity(0.14), radius: 4, y: 2)
                    }
                }
                .contentShape(.capsule)
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(chosen ? .isSelected : [])
    }
}

private struct AppearanceChoice: View {
    let appearance: Appearance
    let chosen: Bool
    let onChoose: () -> Void

    var body: some View {
        Button(action: onChoose) {
            VStack(spacing: 10) {
                Swatch(appearance: appearance).frame(width: 40, height: 40)
                Text(appearance.name)
                    .typeStyle(.label)
                    .foregroundStyle(Palette.text)
                    .lineLimit(1)
                    .minimumScaleFactor(0.5)
            }
            .padding(8)
            .frame(maxWidth: .infinity, minHeight: 100)
            .background(Palette.card, in: .rect(cornerRadius: 20))
            .overlay {
                RoundedRectangle(cornerRadius: 20)
                    .strokeBorder(chosen ? Palette.accent : Palette.hairline, lineWidth: chosen ? 2 : 1)
            }
            .contentShape(.rect(cornerRadius: 20))
        }
        .buttonStyle(.plain)
        .accessibilityAddTraits(chosen ? .isSelected : [])
    }
}

// The morning sky, the night sky, or half of each for System.
private struct Swatch: View {
    let appearance: Appearance

    var body: some View {
        ZStack {
            if appearance != .dark { AngledGradient(gradient: Palette.sky(.morning, dark: false)) }
            if appearance != .light {
                AngledGradient(gradient: Palette.sky(.evening, dark: true))
                    .mask(alignment: .trailing) {
                        Rectangle().frame(width: appearance == .dark ? 40 : 20)
                    }
            }
        }
        .clipShape(.circle)
        .overlay { Circle().strokeBorder(Palette.outline.opacity(0.4), lineWidth: 1) }
    }
}
