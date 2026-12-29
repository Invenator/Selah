import SwiftUI

// The first launch: a short welcome, then a page that explains alerts before iOS asks.
struct FirstOpenScreen: View {
    let partOfDay: PartOfDay
    // False when iOS has already been answered, and then there is nothing to explain.
    let explainsAlerts: Bool
    let onAllowAlerts: () async -> Void
    let onDone: () -> Void

    @State private var explaining = false
    @State private var asking = false

    var body: some View {
        if explaining {
            alerts.transition(.opacity)
        } else {
            welcome.transition(.opacity)
        }
    }

    private var welcome: some View {
        FirstOpenPage(partOfDay: partOfDay, sunRises: true) {
            Sun(size: 120, ring: 24)
        } words: {
            Text("Selah")
                .typeStyle(.welcomeName)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
            Text("God's Embassy")
                .typeStyle(.section)
                .foregroundStyle(Palette.headerMuted)
                .padding(.top, 6)
            Text("A few quiet minutes with God, every morning.")
                .typeStyle(.welcomeLine)
                .foregroundStyle(Palette.text)
                .frame(maxWidth: 300)
                .padding(.top, 26)
        } actions: {
            Button("Begin") {
                if explainsAlerts {
                    withAnimation(.easeOut(duration: 0.25)) { explaining = true }
                    AccessibilityNotification.ScreenChanged().post()
                } else {
                    onDone()
                }
            }
            .buttonStyle(PrimaryButtonStyle())
        }
    }

    private var alerts: some View {
        FirstOpenPage(partOfDay: partOfDay, sunRises: false) {
            Sun(size: 84, ring: 14).overlay {
                Image(systemName: "bell")
                    .font(.system(size: 32))
                    .foregroundStyle(Palette.onSunGold)
            }
        } words: {
            Text("A gentle morning alert")
                .typeStyle(.pageTitle)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
            Text("Selah can tell you at 5:30 AM when the day's devotional is ready. In Settings you can turn this off, or add a reminder at a time you pick.")
                .typeStyle(.date)
                .foregroundStyle(Palette.muted)
                .frame(maxWidth: 340)
                .padding(.top, 12)
            Text("Next, your iPhone will ask to allow notifications.")
                .typeStyle(.detail)
                .foregroundStyle(Palette.muted)
                .frame(maxWidth: 340)
                .padding(.top, 14)
        } actions: {
            Button("Continue") {
                asking = true
                Task {
                    await onAllowAlerts()
                    onDone()
                }
            }
            .buttonStyle(PrimaryButtonStyle())
            Button(action: onDone) {
                Text("Not now")
                    .typeStyle(.button)
                    .foregroundStyle(Palette.accent)
                    .frame(maxWidth: .infinity, minHeight: 48)
                    .contentShape(.rect)
            }
            .buttonStyle(.plain)
            .padding(.top, 8)
        }
        .disabled(asking)
    }
}

// A picture against the sky, words under it and buttons at the bottom. Scrolls when large text
// or a short screen leaves too little room.
private struct FirstOpenPage<Picture: View, Words: View, Actions: View>: View {
    let partOfDay: PartOfDay
    // The page covers the foot of the sun, as if it were just coming up.
    let sunRises: Bool
    @ViewBuilder let picture: Picture
    @ViewBuilder let words: Words
    @ViewBuilder let actions: Actions

    @Environment(\.colorScheme) private var colorScheme
    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        GeometryReader { screen in
            let edges = screen.safeAreaInsets
            let height = screen.size.height + edges.top + edges.bottom
            ScrollView {
                VStack(spacing: 0) {
                    sky(height: max(240, height * skyShare))
                    VStack(spacing: 0) { words }
                        .multilineTextAlignment(.center)
                        .padding(.horizontal, 28)
                    Spacer(minLength: 32)
                    VStack(spacing: 0) { actions }
                        .frame(maxWidth: 480)
                        .padding(.horizontal, 24)
                        .padding(.bottom, edges.bottom + 12)
                }
                .frame(maxWidth: .infinity, minHeight: height)
            }
            .scrollBounceBehavior(.basedOnSize)
            .ignoresSafeArea()
        }
        .background(Palette.background.ignoresSafeArea())
    }

    // Very large text needs the room more than the sky does.
    private var skyShare: CGFloat {
        if typeSize.isAccessibilitySize { return 0.28 }
        return sunRises ? 0.53 : 0.48
    }

    private func sky(height: CGFloat) -> some View {
        ZStack(alignment: .bottom) {
            AngledGradient(gradient: Palette.sky(partOfDay, dark: colorScheme == .dark))
            if !sunRises { horizon(180) }
            picture.padding(.bottom, sunRises ? 56 : 92) // the glow reaches 90 past the sun
            if sunRises { horizon(110) }
        }
        .frame(height: height)
        .clipped()
        .pinnedToTop()
        .accessibilityHidden(true)
    }

    private func horizon(_ height: CGFloat) -> some View {
        LinearGradient(
            colors: [Palette.background.opacity(0), Palette.background],
            startPoint: .top,
            endPoint: .bottom
        )
        .frame(height: height)
    }
}

#if DEBUG
#Preview("Welcome") {
    FirstOpenScreen(partOfDay: .morning, explainsAlerts: true, onAllowAlerts: {}, onDone: {})
}

#Preview("Welcome, evening, dark") {
    FirstOpenScreen(partOfDay: .evening, explainsAlerts: true, onAllowAlerts: {}, onDone: {})
        .preferredColorScheme(.dark)
}
#endif
