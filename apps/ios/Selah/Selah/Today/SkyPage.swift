import SwiftUI

// The scrolling page every Today state shares: sky, sun, greeting and date, then the content.
struct SkyPage<Content: View>: View {
    let partOfDay: PartOfDay
    let date: String
    @ViewBuilder let content: Content

    private let headerTop: CGFloat = 22

    var body: some View {
        BarPage(title: "") { edges in
            VStack(alignment: .leading, spacing: 0) {
                Text(partOfDay.greeting)
                    .typeStyle(.greeting)
                    .foregroundStyle(Palette.text)
                Text(Day.written(date))
                    .typeStyle(.date)
                    .foregroundStyle(Palette.headerMuted)
                    .padding(.top, 4)
                    .anchorPreference(key: DateLineKey.self, value: .bounds) { $0 }
                    .padding(.bottom, 30)
                content
            }
            .pageColumn(edges, top: headerTop)
            .backgroundPreferenceValue(DateLineKey.self, alignment: .top) { dateLine in
                GeometryReader { page in
                    Sky(
                        partOfDay: partOfDay,
                        greetingTop: edges.top + headerTop,
                        dateBottom: dateLine.map { page[$0].maxY } ?? 0
                    )
                    .pinnedToTop()
                }
            }
        }
    }
}

// Tells the sky where the date ends, so the sky and the evening sun fit any text size.
private struct DateLineKey: PreferenceKey {
    static var defaultValue: Anchor<CGRect>? { nil }

    static func reduce(value: inout Anchor<CGRect>?, nextValue: () -> Anchor<CGRect>?) {
        value = value ?? nextValue()
    }
}

// The sunrise behind the top of the page. The bottom fades into the page.
private struct Sky: View {
    let partOfDay: PartOfDay
    let greetingTop: CGFloat
    let dateBottom: CGFloat

    @Environment(\.colorScheme) private var colorScheme
    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        AngledGradient(gradient: Palette.sky(partOfDay, dark: colorScheme == .dark))
            .overlay(alignment: .topTrailing) {
                Sun(size: sun.size)
                    .padding(.top, sun.top)
                    .padding(.trailing, sun.right)
            }
            .overlay(alignment: .bottom) {
                LinearGradient(
                    colors: [Palette.background.opacity(0), Palette.background],
                    startPoint: .top,
                    endPoint: .bottom
                )
                .frame(height: 90)
            }
            .frame(height: dateBottom + 74)
            .clipped() // keeps the sun's glow from spilling past the fade
            .accessibilityHidden(true)
    }

    // From the mockup: beside the greeting in the morning, high in the afternoon, and setting
    // under the date in the evening. In the afternoon it keeps clear of the bar's buttons.
    // Large text leaves no room beside it, so it stays under the date.
    private var sun: (top: CGFloat, right: CGFloat, size: CGFloat) {
        if partOfDay == .evening || typeSize > .xxLarge { return (dateBottom - 2, 118, 58) }
        if partOfDay == .morning { return (greetingTop + 20, 40, 60) }
        return (greetingTop - 62, 128, 52)
    }
}

struct Sun: View {
    let size: CGFloat
    // How far the first pale ring reaches past the sun. The second goes about twice as far.
    var ring: CGFloat = 16

    var body: some View {
        Circle()
            .fill(RadialGradient(
                stops: [
                    .init(color: Palette.sunLight, location: 0),
                    .init(color: Palette.sunGold, location: 0.62),
                    .init(color: Palette.sunEdge, location: 1),
                ],
                center: UnitPoint(x: 0.4, y: 0.38),
                startRadius: 0,
                endRadius: size * 0.85
            ))
            .frame(width: size, height: size)
            .background { Circle().fill(Palette.sunGold.opacity(0.16)).padding(-ring) }
            .background { Circle().fill(Palette.sunGold.opacity(0.08)).padding(-ring * 2.125) }
            .background {
                let reach = size / 2 + 90
                RadialGradient(
                    colors: [Palette.sunHaze.opacity(0.35), Palette.sunHaze.opacity(0)],
                    center: .center,
                    startRadius: size / 2,
                    endRadius: reach
                )
                .frame(width: reach * 2, height: reach * 2)
            }
    }
}
