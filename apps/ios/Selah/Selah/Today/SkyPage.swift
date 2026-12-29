import SwiftUI

// The scrolling page every Today state shares: sky, sun, greeting and date, then the content.
struct SkyPage<Content: View>: View {
    let partOfDay: PartOfDay
    let date: String
    @ViewBuilder let content: Content

    @State private var scrolled = false

    var body: some View {
        GeometryReader { screen in
            let edges = screen.safeAreaInsets
            ScrollView {
                VStack(alignment: .leading, spacing: 0) {
                    header
                    content.padding(.top, 80)
                }
                .frame(maxWidth: 640, alignment: .leading) // keeps lines readable on wide screens
                .padding(.horizontal, 20)
                .padding(.bottom, 24)
                .padding(EdgeInsets(top: edges.top + 8, leading: edges.leading, bottom: 0, trailing: edges.trailing))
                .frame(maxWidth: .infinity)
                .backgroundPreferenceValue(DateLineKey.self, alignment: .top) { dateLine in
                    GeometryReader { page in
                        Sky(
                            partOfDay: partOfDay,
                            statusBar: edges.top,
                            dateBottom: dateLine.map { page[$0].maxY } ?? 0
                        )
                        // Pulling the page down keeps the sky against the top of the screen.
                        .visualEffect { sky, place in
                            sky.offset(y: -max(0, place.frame(in: .scrollView).minY))
                        }
                    }
                }
                .background {
                    GeometryReader { page in
                        let moved = page.frame(in: .scrollView).minY < -1
                        Color.clear.onChange(of: moved) { scrolled = moved }
                    }
                }
            }
            .ignoresSafeArea(edges: [.top, .horizontal])
            // Once the page scrolls, a strip keeps the text from running under the clock.
            .overlay(alignment: .top) {
                Rectangle()
                    .fill(.bar)
                    .frame(height: edges.top)
                    .ignoresSafeArea(edges: [.top, .horizontal])
                    .opacity(scrolled ? 1 : 0)
                    .animation(.easeOut(duration: 0.2), value: scrolled)
                    .allowsHitTesting(false)
                    .accessibilityHidden(true)
            }
        }
        .background(Palette.background.ignoresSafeArea())
    }

    private var header: some View {
        VStack(alignment: .leading, spacing: 0) {
            HStack(alignment: .firstTextBaseline, spacing: 8) {
                Text("Selah").typeStyle(.name).foregroundStyle(Palette.text)
                Text("God's Embassy").typeStyle(.captionBold).foregroundStyle(Palette.headerMuted)
            }
            .accessibilityElement(children: .combine)
            Text(partOfDay.greeting)
                .typeStyle(.greeting)
                .foregroundStyle(Palette.text)
                .padding(.top, 44)
            Text(Day.written(date))
                .typeStyle(.date)
                .foregroundStyle(Palette.headerMuted)
                .padding(.top, 4)
                .anchorPreference(key: DateLineKey.self, value: .bounds) { $0 }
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
    let statusBar: CGFloat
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
    // under the date in the evening. Large text leaves no room beside it, so it stays under the date.
    private var sun: (top: CGFloat, right: CGFloat, size: CGFloat) {
        if partOfDay == .evening || typeSize > .xxLarge { return (dateBottom - 2, 118, 58) }
        if partOfDay == .morning { return (statusBar + 96, 40, 60) }
        return (statusBar + 16, 66, 52)
    }
}

private struct Sun: View {
    let size: CGFloat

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
            .background { Circle().fill(Palette.sunGold.opacity(0.16)).padding(-16) }
            .background { Circle().fill(Palette.sunGold.opacity(0.08)).padding(-34) }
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
