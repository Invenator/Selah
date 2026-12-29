import SwiftUI

// One past devotional, in the same layout as Today.
struct ReaderScreen: View {
    let textSize: Int
    let onOpenText: (() -> Void)?
    let onShare: (String) -> Void
    let sync: SyncModel

    @State private var model: ReaderModel
    @Environment(\.colorScheme) private var colorScheme

    init(
        date: String, textSize: Int, sync: SyncModel,
        onOpenText: (() -> Void)?, onShare: @escaping (String) -> Void
    ) {
        self.textSize = textSize
        self.sync = sync
        self.onOpenText = onOpenText
        self.onShare = onShare
        _model = State(initialValue: ReaderModel(date: date))
    }

    var body: some View {
        BarPage(title: title) { edges in
            Group {
                switch model.state {
                case .loading:
                    Color.clear.frame(height: 1)
                case .failed:
                    ErrorCard { Task { await model.load() } }
                case .ready(let devotional):
                    VStack(alignment: .leading, spacing: 6) {
                        Text(Day.written(devotional.date))
                            .typeStyle(.label)
                            .foregroundStyle(Palette.headerMuted)
                        DevotionalContent(devotional: devotional, textSize: textSize)
                    }
                }
            }
            .pageColumn(edges)
            .background(alignment: .top) { sky(height: edges.top + 194).pinnedToTop() }
        }
        .toolbar {
            TextButton(action: onOpenText)
            ShareButton(action: share)
        }
        .task(id: sync.arrivals) { await model.load() }
    }

    private var share: (() -> Void)? {
        if case .ready(let devotional) = model.state { { onShare(devotional.date) } } else { nil }
    }

    private var title: String {
        if case .ready(let devotional) = model.state { devotional.title } else { "" }
    }

    // Today's sky, fainter and with no sun.
    private func sky(height: CGFloat) -> some View {
        AngledGradient(gradient: Palette.sky(.now, dark: colorScheme == .dark))
            .opacity(0.55)
            .overlay(alignment: .bottom) {
                LinearGradient(
                    colors: [Palette.background.opacity(0), Palette.background],
                    startPoint: .top,
                    endPoint: .bottom
                )
                .frame(height: 150)
            }
            .frame(height: height)
            .accessibilityHidden(true)
    }
}
