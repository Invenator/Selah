import SwiftUI

// Morning Light colours, from design/themes/morning-light.md.
// Each one has a Dawn (light) and a Dusk (dark) value and switches by itself.
enum Palette {
    static let background = Color(dawn: 0xFFF8F1, dusk: 0x1B1A24)
    static let card = Color(dawn: 0xFFFFFF, dusk: 0x262433)
    static let text = Color(dawn: 0x2B2420, dusk: 0xF3EEE8)
    static let muted = Color(dawn: 0x6E625A, dusk: 0xB3AAB8)
    static let headerMuted = Color(dawn: 0x5F544D, dusk: 0xB3AAB8)
    static let accent = Color(dawn: 0xB4492A, dusk: 0xF2A27E)
    static let onAccent = Color(dawn: 0xFFFFFF, dusk: 0x1B1A24)
    static let accentTint = Color(dawn: 0xB4492A, dusk: 0xF2A27E).opacity(0.12)
    static let outline = Color(dawn: 0x9A8E85, dusk: 0x7A7390)
    static let verseCard = Color(dawn: 0xFFF1E6, dusk: 0x2E2A3C)
    // The day circles in the Past list: gold, fainter on dark.
    static let dayTint = Color(uiColor: UIColor {
        UIColor(hex: 0xFFD700).withAlphaComponent($0.userInterfaceStyle == .dark ? 0.16 : 0.24)
    })
    static let sheet = Color(dawn: 0xFFF8F1, dusk: 0x211F2C)
    static let track = Color(dawn: 0xF3E9DF, dusk: 0x302D3D)
    static let hairline = Color(dawn: 0xF1E7DD, dusk: 0x34313F)
    static let doneTick = Color(dawn: 0x3F7D5A, dusk: 0x8CCFA8)
    static let shadow = Color(dawn: 0x784828, dusk: 0x000000)

    // The sun looks the same in both modes.
    static let sunGold = Color(hex: 0xFFD700)
    static let onSunGold = Color(hex: 0x2B2420)
    static let sunLight = Color(hex: 0xFFE866)
    static let sunEdge = Color(hex: 0xF7C600)
    static let sunHaze = Color(hex: 0xFFC850)
    // The small sun or moon beside the reminder's time.
    static let sunInk = Color(dawn: 0x8A6A00, dusk: 0xFFD700)
    static let moonInk = Color(dawn: 0x4E4690, dusk: 0xC9C2F0)
    static let moonTint = Color(hex: 0x786EB4).opacity(0.16)

    // Decoration only: the sky behind the header, and the panel behind the blessing.
    static func sky(_ partOfDay: PartOfDay, dark: Bool) -> Gradient {
        switch (partOfDay, dark) {
        case (.morning, false): gradient((0xE6E2F5, 0), (0xFBD3D0, 0.5), (0xFFE3C7, 1))
        case (.afternoon, false): gradient((0xFFF1DC, 0), (0xFFE3C7, 0.55), (0xFFEBDD, 1))
        case (.evening, false): gradient((0xDCD6F0, 0), (0xE6E2F5, 0.4), (0xFBD3D0, 1))
        case (.morning, true): gradient((0x2A2540, 0), (0x3B2A3A, 1))
        case (.afternoon, true): gradient((0x2E2A45, 0), (0x3B2E3E, 1))
        case (.evening, true): gradient((0x201D33, 0), (0x2A2540, 0.55), (0x3B2A3A, 1))
        }
    }

    static func blessing(dark: Bool) -> Gradient {
        dark
            ? gradient((0x2A2540, 0), (0x3B2A3A, 1))
            : gradient((0xFFF1E6, 0), (0xFDE3DC, 0.6), (0xF1ECF8, 1))
    }

    private static func gradient(_ stops: (UInt32, CGFloat)...) -> Gradient {
        Gradient(stops: stops.map { .init(color: Color(hex: $0.0), location: $0.1) })
    }
}

extension Color {
    init(hex: UInt32) {
        self.init(uiColor: UIColor(hex: hex))
    }

    init(dawn: UInt32, dusk: UInt32) {
        self.init(uiColor: UIColor { $0.userInterfaceStyle == .dark ? UIColor(hex: dusk) : UIColor(hex: dawn) })
    }
}

private extension UIColor {
    convenience init(hex: UInt32) {
        self.init(
            red: CGFloat((hex >> 16) & 0xFF) / 255,
            green: CGFloat((hex >> 8) & 0xFF) / 255,
            blue: CGFloat(hex & 0xFF) / 255,
            alpha: 1
        )
    }
}

// Fills its space with a gradient at the mockup's angle: 180 degrees runs straight down, less leans right.
struct AngledGradient: View {
    let gradient: Gradient
    var angle = Angle(degrees: 165)

    var body: some View {
        GeometryReader { proxy in
            let (width, height) = (proxy.size.width, proxy.size.height)
            let (x, y) = (sin(angle.radians), -cos(angle.radians))
            let half = (width * abs(x) + height * abs(y)) / 2
            let reach = CGSize(width: x * half / max(width, 1), height: y * half / max(height, 1))
            LinearGradient(
                gradient: gradient,
                startPoint: UnitPoint(x: 0.5 - reach.width, y: 0.5 - reach.height),
                endPoint: UnitPoint(x: 0.5 + reach.width, y: 0.5 + reach.height)
            )
        }
    }
}
