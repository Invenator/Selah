import CoreText
import SwiftUI

// The two fonts, in Fonts/. Both are free under the SIL Open Font License (apps/ios/licenses).
// One file holds every weight, so each style below picks its own.
enum Typeface: String {
    case fraunces
    case frauncesItalic = "fraunces_italic"
    case nunitoSans = "nunito_sans"

    private static let descriptors: [Typeface: CTFontDescriptor] = {
        var found: [Typeface: CTFontDescriptor] = [:]
        for face in [Typeface.fraunces, .frauncesItalic, .nunitoSans] {
            guard
                let url = Bundle.main.url(forResource: face.rawValue, withExtension: "ttf"),
                let all = CTFontManagerCreateFontDescriptorsFromURL(url as CFURL) as? [CTFontDescriptor]
            else { continue }
            found[face] = all.first
        }
        return found
    }()

    func font(size: CGFloat, weight: CGFloat, slanted: Bool = false) -> CTFont {
        guard let base = Self.descriptors[self] else {
            assertionFailure("\(rawValue).ttf is missing from the app")
            return CTFontCreateUIFontForLanguage(.system, size, nil)!
        }
        var axes = [Self.axis("wght"): weight]
        // Fraunces changes shape with size. The design uses its 72 pt shape everywhere.
        if self != .nunitoSans { axes[Self.axis("opsz")] = 72 }
        let descriptor = CTFontDescriptorCreateCopyWithAttributes(
            base, [kCTFontVariationAttribute: axes] as CFDictionary
        )
        // Nunito Sans has no italic file here, so italics lean the upright letters.
        var matrix = CGAffineTransform(a: 1, b: 0, c: slanted ? 0.2 : 0, d: 1, tx: 0, ty: 0)
        return CTFontCreateWithFontDescriptor(descriptor, size, &matrix)
    }

    // Font files name an axis with four letters packed into one number.
    private static func axis(_ name: String) -> Int {
        name.utf8.reduce(0) { $0 << 8 | Int($1) }
    }
}

// One text style from the design sheet, in points. It grows with the iPhone's text size setting.
struct TypeStyle {
    var face: Typeface
    var weight: CGFloat = 400
    var size: CGFloat
    var line: CGFloat
    // How fast it grows: large titles grow less than body text.
    var growsLike: UIFont.TextStyle = .body

    static let name = TypeStyle(face: .fraunces, weight: 600, size: 20, line: 24, growsLike: .title3)
    static let greeting = TypeStyle(face: .fraunces, weight: 500, size: 36, line: 42, growsLike: .largeTitle)
    static let welcomeName = TypeStyle(face: .fraunces, weight: 600, size: 56, line: 60, growsLike: .largeTitle)
    static let welcomeLine = TypeStyle(face: .fraunces, size: 22, line: 30, growsLike: .title2)
    static let pageTitle = TypeStyle(face: .fraunces, weight: 600, size: 34, line: 41, growsLike: .largeTitle)
    static let cardTitle = TypeStyle(face: .fraunces, weight: 600, size: 23, line: 29, growsLike: .title2)
    static let footerName = TypeStyle(face: .fraunces, weight: 600, size: 22, line: 28, growsLike: .title2)
    static let author = TypeStyle(face: .fraunces, weight: 600, size: 18, line: 24)
    static let iconLetters = TypeStyle(face: .fraunces, weight: 600, size: 15, line: 18)
    static let date = TypeStyle(face: .nunitoSans, weight: 600, size: 16, line: 22)
    static let sheetTitle = TypeStyle(face: .nunitoSans, weight: 800, size: 17, line: 24)
    static let dayNumber = TypeStyle(face: .nunitoSans, weight: 600, size: 16, line: 22)
    static let button = TypeStyle(face: .nunitoSans, weight: 700, size: 16, line: 22)
    static let section = TypeStyle(face: .nunitoSans, weight: 700, size: 15, line: 20)
    static let note = TypeStyle(face: .nunitoSans, size: 15, line: 22)
    static let label = TypeStyle(face: .nunitoSans, weight: 700, size: 14, line: 20)
    static let detail = TypeStyle(face: .nunitoSans, size: 14, line: 20)
    static let caption = TypeStyle(face: .nunitoSans, size: 13, line: 18, growsLike: .footnote)
    static let weekday = TypeStyle(face: .nunitoSans, weight: 700, size: 12, line: 16, growsLike: .caption1)
    static let captionBold = TypeStyle(face: .nunitoSans, weight: 700, size: 13, line: 18, growsLike: .footnote)

    func scale(_ typeSize: DynamicTypeSize) -> CGFloat {
        let traits = UITraitCollection(preferredContentSizeCategory: UIContentSizeCategory(typeSize))
        return UIFontMetrics(forTextStyle: growsLike).scaledValue(for: 100, compatibleWith: traits) / 100
    }

    func font(_ typeSize: DynamicTypeSize, bold: Bool = false, italic: Bool = false) -> CTFont {
        face.font(size: size * scale(typeSize), weight: bold ? max(weight, 700) : weight, slanted: italic)
    }
}

// The styles that also grow with the app's own text size, 0 (smallest) to 4.
struct ReadingStyles {
    let title, body, heading, number, keyVerse, blessing: TypeStyle

    init(textSize: Int) {
        let step = min(max(textSize, 0), 4)
        let body: CGFloat = [15, 16, 17, 20, 23][step]
        let title: CGFloat = [26, 27, 28, 31, 34][step]
        let bodyLine = body * 1.55
        self.title = TypeStyle(face: .fraunces, weight: 600, size: title, line: title * 1.2, growsLike: .title1)
        self.body = TypeStyle(face: .nunitoSans, size: body, line: bodyLine)
        heading = TypeStyle(face: .nunitoSans, weight: 700, size: body, line: bodyLine)
        number = TypeStyle(face: .fraunces, weight: 600, size: body, line: bodyLine)
        keyVerse = TypeStyle(face: .fraunces, size: body + 1, line: (body + 1) * 1.5)
        blessing = TypeStyle(face: .frauncesItalic, size: body + 3, line: (body + 3) * 1.45)
    }
}

extension View {
    func typeStyle(_ style: TypeStyle) -> some View {
        modifier(TypeStyleModifier(style: style))
    }
}

private struct TypeStyleModifier: ViewModifier {
    let style: TypeStyle
    @Environment(\.dynamicTypeSize) private var typeSize

    func body(content: Content) -> some View {
        let font = style.font(typeSize)
        let natural = CTFontGetAscent(font) + CTFontGetDescent(font) + CTFontGetLeading(font)
        // SwiftUI sets the space between lines, so add what the font is missing.
        let gap = max(0, style.line * style.scale(typeSize) - natural)
        content
            .font(Font(font))
            .lineSpacing(gap)
            .padding(.vertical, gap / 2)
    }
}
