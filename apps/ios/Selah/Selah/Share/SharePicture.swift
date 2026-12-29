import SwiftUI

// The square picture people receive. It has its own fixed size and always uses the light
// colours, so dark mode, the iPhone's text size and the screen never change it.
struct SharePicture: View {
    let devotional: Devotional
    let verseSize: CGFloat

    static let side: CGFloat = 330
    static let pixels: CGFloat = 1080
    // The verse takes the first of these that leaves it whole.
    static let verseSizes = Array(stride(from: CGFloat(20), through: 6, by: -0.5))

    private static let text = Color(hex: 0x2B2420)
    private static let muted = Color(hex: 0x5F544D)
    private static let accent = Color(hex: 0x963A1E)

    var body: some View {
        words
            .frame(width: Self.side, height: Self.side)
            .background(alignment: .topTrailing) { sunrise }
            .clipped()
    }

    private var words: some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack(alignment: .firstTextBaseline, spacing: 8) {
                Text(verbatim: "Selah").typeStyle(.footerName).foregroundStyle(Self.text)
                Text(Day.writtenWithYear(devotional.date)).typeStyle(.weekday).foregroundStyle(Self.muted)
            }
            Spacer(minLength: 10)
            Text("“\(devotional.keyVerse.text)”")
                .typeStyle(TypeStyle(face: .fraunces, size: verseSize, line: verseSize * 1.42))
                .foregroundStyle(Self.text)
            Text("\(devotional.keyVerse.reference) · \(devotional.keyVerse.translation)")
                .typeStyle(.captionBold)
                .foregroundStyle(Self.accent)
                .padding(.top, 10)
            Spacer(minLength: 10)
            // On one line with the church's name, or above it when the title is long.
            ViewThatFits(in: .horizontal) {
                Text("\(devotional.title) · God's Embassy").lineLimit(1)
                Text("\(devotional.title)\nGod's Embassy")
            }
            .typeStyle(.weekday)
            .foregroundStyle(Self.muted)
        }
        .frame(width: Self.side - 28 * 2, alignment: .leading)
        .padding(EdgeInsets(top: 28, leading: 28, bottom: 24, trailing: 28))
        .dynamicTypeSize(.large)
    }

    private var sunrise: some View {
        AngledGradient(gradient: Palette.sky(.morning, dark: false), angle: .degrees(160))
            .overlay(alignment: .topTrailing) {
                Circle()
                    .fill(RadialGradient(
                        stops: [
                            .init(color: Palette.sunGold.opacity(0.95), location: 0),
                            .init(color: Palette.sunGold.opacity(0.55), location: 0.38),
                            .init(color: Palette.sunGold.opacity(0), location: 0.7),
                        ],
                        center: .center,
                        startRadius: 0,
                        endRadius: 65 * 2.0.squareRoot() // the mockup measures to the corner of its box
                    ))
                    .frame(width: 130, height: 130)
                    .offset(x: 30, y: -30)
            }
    }

    // Nil when even the smallest size doesn't fit, so a cut-off verse is never sent.
    @MainActor
    static func fittingVerseSize(for devotional: Devotional) -> CGFloat? {
        verseSizes.first { size in
            let words = SharePicture(devotional: devotional, verseSize: size).words
                .fixedSize(horizontal: false, vertical: true)
            let room = CGSize(width: side, height: .greatestFiniteMagnitude)
            return UIHostingController(rootView: words).sizeThatFits(in: room).height <= side
        }
    }

    @MainActor
    static func draw(_ devotional: Devotional) -> UIImage? {
        guard let size = fittingVerseSize(for: devotional) else { return nil }
        let renderer = ImageRenderer(content: SharePicture(devotional: devotional, verseSize: size))
        renderer.scale = pixels / side
        renderer.isOpaque = true
        return renderer.uiImage
    }
}
