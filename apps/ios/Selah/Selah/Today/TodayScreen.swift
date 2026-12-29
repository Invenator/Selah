import SwiftUI

// The app's first screen. It draws what the model gives it and never touches storage itself.
struct TodayScreen: View {
    @Bindable var model: TodayModel

    var body: some View {
        NavigationStack {
            page
                .toolbar(.hidden, for: .navigationBar)
                .navigationDestination(isPresented: $model.readingYesterday) {
                    if case .empty(_, let yesterday?) = model.state {
                        devotionalPage(yesterday)
                            .toolbarBackground(.hidden, for: .navigationBar)
                            .navigationBarTitleDisplayMode(.inline)
                    }
                }
        }
        .tint(Palette.accent)
    }

    @ViewBuilder
    private var page: some View {
        switch model.state {
        case .loading:
            ProgressView()
                .frame(maxWidth: .infinity, maxHeight: .infinity)
                .background(Palette.background.ignoresSafeArea())
        case .ready(let devotional):
            devotionalPage(devotional)
        case .empty(let date, let yesterday):
            SkyPage(partOfDay: model.partOfDay, date: date) {
                EmptyCard(onReadYesterday: yesterday == nil ? nil : { model.readingYesterday = true })
            }
        case .failed(let date):
            SkyPage(partOfDay: model.partOfDay, date: date) {
                ErrorCard(onRetry: model.retry)
            }
        }
    }

    private func devotionalPage(_ devotional: Devotional) -> some View {
        SkyPage(partOfDay: model.partOfDay, date: devotional.date) {
            VStack(spacing: 32) {
                DevotionalContent(devotional: devotional, textSize: Int(model.settings?.textSize ?? 2))
                PageFooter()
            }
        }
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
    SkyPage(partOfDay: .morning, date: "2026-12-24") { DevotionalContent(devotional: sample, textSize: 2) }
}

#Preview("Afternoon") {
    SkyPage(partOfDay: .afternoon, date: "2026-12-24") { DevotionalContent(devotional: sample, textSize: 2) }
}

#Preview("Evening, dark") {
    SkyPage(partOfDay: .evening, date: "2026-12-24") { DevotionalContent(devotional: sample, textSize: 2) }
        .preferredColorScheme(.dark)
}

#Preview("Couldn't load") {
    SkyPage(partOfDay: .morning, date: "2026-12-24") { ErrorCard(onRetry: {}) }
}

#Preview("Every kind of text") {
    ScrollView { DevotionalContent(devotional: sample, textSize: 4).padding(20) }
        .background(Palette.background)
}
#endif
