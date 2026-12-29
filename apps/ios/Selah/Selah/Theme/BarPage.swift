import SwiftUI

// A scrolling page under the navigation bar. The bar is clear at the top of the page. Once the
// page scrolls, the bar fills in, so text never runs under the clock or the buttons, and then
// shows the page's title.
struct BarPage<Content: View>: View {
    let title: String
    // Gets the space the bar and the screen's edges take, so a sky can still reach behind them.
    @ViewBuilder let content: (EdgeInsets) -> Content

    @State private var scrolled = false
    @State private var showsTitle = false

    var body: some View {
        GeometryReader { screen in
            let edges = screen.safeAreaInsets
            ScrollView {
                content(edges)
                    .background {
                        GeometryReader { page in
                            let top = page.frame(in: .scrollView).minY
                            Color.clear
                                .onChange(of: top < -1) { scrolled = top < -1 }
                                .onChange(of: top < -44) { showsTitle = top < -44 }
                        }
                    }
            }
            .ignoresSafeArea(edges: [.top, .horizontal])
            .hidesSystemBarFade()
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
        .toolbarBackground(.hidden, for: .navigationBar)
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            ToolbarItem(placement: .principal) {
                // The page has the same title as a heading, so VoiceOver skips this copy.
                Text(title)
                    .typeStyle(.button)
                    .foregroundStyle(Palette.text)
                    .lineLimit(1)
                    .dynamicTypeSize(...DynamicTypeSize.xLarge)
                    .opacity(showsTitle ? 1 : 0)
                    .animation(.easeOut(duration: 0.16), value: showsTitle)
                    .accessibilityHidden(true)
            }
        }
    }
}

// Opens the share preview. Only there when the page has a devotional to send.
struct ShareButton: ToolbarContent {
    let action: (() -> Void)?

    var body: some ToolbarContent {
        ToolbarItem(placement: .topBarTrailing) {
            if let action {
                Button(action: action) { Image(systemName: "square.and.arrow.up") }
                    .foregroundStyle(Palette.text)
                    .accessibilityLabel("Share")
            }
        }
    }
}

// The "Aa" button that opens the text and appearance sheet.
struct TextButton: ToolbarContent {
    let action: (() -> Void)?

    var body: some ToolbarContent {
        ToolbarItem(placement: .topBarTrailing) {
            if let action {
                Button(action: action) {
                    Text(verbatim: "Aa").typeStyle(.author).dynamicTypeSize(.large)
                }
                .foregroundStyle(Palette.text)
                .accessibilityLabel("Text and appearance")
            }
        }
    }
}

private extension View {
    // iOS 26 adds its own fade under the bar. Our page always reaches behind the bar, so the
    // fade would show even before scrolling.
    @ViewBuilder
    func hidesSystemBarFade() -> some View {
        if #available(iOS 26, *) { scrollEdgeEffectHidden(true, for: .top) } else { self }
    }
}

extension View {
    // The page's one column: under the bar, inside the margins, and never too wide to read.
    func pageColumn(_ edges: EdgeInsets, top: CGFloat = 8) -> some View {
        frame(maxWidth: 640, alignment: .leading)
            .padding(.horizontal, 20)
            .padding(.bottom, 24)
            .padding(EdgeInsets(
                top: edges.top + top, leading: edges.leading, bottom: 0, trailing: edges.trailing
            ))
            .frame(maxWidth: .infinity)
    }

    // Pulling a page down keeps its sky against the top of the screen.
    func pinnedToTop() -> some View {
        visualEffect { sky, place in
            sky.offset(y: -max(0, place.frame(in: .scrollView).minY))
        }
    }
}
