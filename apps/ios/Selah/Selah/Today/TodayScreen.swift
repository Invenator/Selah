import SwiftUI

// The app's first screen. It draws what the model gives it and never touches storage itself.
struct TodayScreen: View {
    let model: TodayModel
    // Nil until the opened days have loaded.
    let opened: OpenedDays?
    let textSize: Int
    let onOpenDay: (String) -> Void
    let onOpenCalendar: () -> Void
    // Nil until there are settings to change.
    let onOpenText: (() -> Void)?
    let onShare: (String) -> Void
    let onRetry: () -> Void
    let onReadPast: () -> Void

    var body: some View {
        page
            .id(model.state.date) // a new day starts at the top, not where yesterday was left
            .navigationTitle("Today") // names the way back from the Reader
            .toolbar {
                if #available(iOS 26, *) {
                    ToolbarItem(placement: .topBarLeading) { SelahName() }.sharedBackgroundVisibility(.hidden)
                } else {
                    ToolbarItem(placement: .topBarLeading) { SelahName() }
                }
                TextButton(action: onOpenText)
                ShareButton(action: share)
            }
    }

    private var share: (() -> Void)? {
        if case .ready(let devotional) = model.state { { onShare(devotional.date) } } else { nil }
    }

    @ViewBuilder
    private var page: some View {
        switch model.state {
        case .loading:
            ProgressView()
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(Palette.background.ignoresSafeArea())
                .toolbar { ToolbarItem(placement: .principal) { Text(verbatim: "") } }
                .navigationBarTitleDisplayMode(.inline)
        case .ready(let devotional):
            SkyPage(partOfDay: model.partOfDay, date: devotional.date) {
                weekStrip(devotional.date)
                VStack(spacing: 32) {
                    DevotionalContent(devotional: devotional, textSize: textSize)
                    PageFooter()
                }
                .padding(.top, 24)
            }
        case .empty(let date, let yesterday):
            SkyPage(partOfDay: model.partOfDay, date: date) {
                weekStrip(date)
                EmptyCard(onReadYesterday: yesterday.map { day in { onOpenDay(day) } })
                    .padding(.top, 24)
            }
        case .failed(let date):
            SkyPage(partOfDay: model.partOfDay, date: date) {
                ErrorCard(onRetry: onRetry, onReadPast: onReadPast).padding(.top, 50)
            }
        }
    }

    // Keeps its place while the opened days load, so the page doesn't jump.
    private func weekStrip(_ date: String) -> some View {
        WeekStrip(
            week: (opened ?? OpenedDays(today: date, devotionals: [])).week,
            onPick: onOpenDay,
            onOpenCalendar: onOpenCalendar
        )
        .opacity(opened == nil ? 0 : 1)
    }
}

// The app's name, at the start of the bar.
private struct SelahName: View {
    var body: some View {
        HStack(alignment: .firstTextBaseline, spacing: 8) {
            Text("Selah").typeStyle(.name).foregroundStyle(Palette.text)
            Text("God's Embassy").typeStyle(.captionBold).foregroundStyle(Palette.headerMuted)
        }
        .fixedSize()
        .dynamicTypeSize(...DynamicTypeSize.xLarge)
        .accessibilityElement(children: .combine)
    }
}

#if DEBUG
private let sample = Devotional(
    date: "2026-12-24",
    title: "Sample title",
    series: "Sample series",
    author: "Sample author",
    keyVerse: KeyVerse(
        reference: "Joshua 1:1-2",
        translation: "NKJV",
        text: "Sample key verse, long enough to run on to a second line."
    ),
    body: [
        Block(kind: .paragraph, spans: [
            Span(text: "A sample paragraph with ", bold: false, italic: false),
            Span(text: "bold", bold: true, italic: false),
            Span(text: " and ", bold: false, italic: false),
            Span(text: "italic", bold: false, italic: true),
            Span(text: " words, running on to a second line.", bold: false, italic: false),
        ]),
        Block(kind: .heading, spans: [Span(text: "Sample heading", bold: false, italic: false)]),
        Block(kind: .numbered(number: 1), spans: [
            Span(text: "First.", bold: true, italic: false),
            Span(text: " A numbered item that runs on to a second line.", bold: false, italic: false),
        ]),
        Block(kind: .bullet, spans: [Span(text: "A bullet item.", bold: false, italic: false)]),
        Block(kind: .quote, spans: [Span(text: "A sample quote.", bold: false, italic: false)]),
    ],
    blessing: "A sample blessing.",
    prayerPoints: ["First prayer point", "Second prayer point"],
    readings: [Reading(book: "Genesis", chapter: 13), Reading(book: "Joshua", chapter: 1), Reading(book: "Mark", chapter: 4)]
)

#Preview("Morning") {
    SkyPage(partOfDay: .morning, date: "2026-12-24") {
        DevotionalContent(devotional: sample, textSize: 2).padding(.top, 50)
    }
}

#Preview("Afternoon") {
    SkyPage(partOfDay: .afternoon, date: "2026-12-24") {
        DevotionalContent(devotional: sample, textSize: 2).padding(.top, 50)
    }
}

#Preview("Evening, dark") {
    SkyPage(partOfDay: .evening, date: "2026-12-24") {
        DevotionalContent(devotional: sample, textSize: 2).padding(.top, 50)
    }
        .preferredColorScheme(.dark)
}

#Preview("Couldn't load") {
    SkyPage(partOfDay: .morning, date: "2026-12-24") { ErrorCard(onRetry: {}, onReadPast: {}) }
}

#Preview("Every kind of text") {
    ScrollView { DevotionalContent(devotional: sample, textSize: 4).padding(20) }
        .background(Palette.background)
}
#endif
