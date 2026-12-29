import SwiftUI

// A devotional from title to author, in the order the ui-flows spec sets.
// Today and the Reader both show this, so the two pages always match.
struct DevotionalContent: View {
    let devotional: Devotional
    let styles: ReadingStyles

    init(devotional: Devotional, textSize: Int) {
        self.devotional = devotional
        styles = ReadingStyles(textSize: textSize)
    }

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            Text(devotional.title)
                .typeStyle(styles.title)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
            Text(devotional.series)
                .typeStyle(.detail)
                .foregroundStyle(Palette.headerMuted)
                .padding(.top, 6)
            KeyVerseCard(verse: devotional.keyVerse, styles: styles)
                .padding(.top, 20)
            BodySection(blocks: devotional.body, styles: styles)
                .padding(.top, 24)
            ReadingsSection(readings: devotional.readings)
                .padding(.top, 32)
            PrayerCard(points: devotional.prayerPoints, styles: styles)
                .padding(.top, 28)
            BlessingPanel(blessing: devotional.blessing, author: devotional.author, styles: styles)
                .padding(.top, 40)
        }
    }
}

private struct KeyVerseCard: View {
    let verse: KeyVerse
    let styles: ReadingStyles

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            IconHeading(icon: .quote, text: "Key verse", style: .label, color: Palette.muted)
            Text(verse.text)
                .typeStyle(styles.keyVerse)
                .foregroundStyle(Palette.text)
            Text("\(verse.reference) · \(verse.translation)")
                .typeStyle(.label)
                .foregroundStyle(Palette.accent)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(20)
        .background(Palette.verseCard, in: .rect(cornerRadius: 24))
    }
}

private struct BodySection: View {
    let blocks: [Block]
    let styles: ReadingStyles

    var body: some View {
        VStack(alignment: .leading, spacing: 0) {
            ForEach(Array(blocks.enumerated()), id: \.offset) { index, block in
                BodyBlock(block: block, styles: styles)
                    .padding(.top, index == 0 ? 0 : (block.isListItem ? 14 : 18))
            }
        }
        .foregroundStyle(Palette.text)
    }
}

private struct BodyBlock: View {
    let block: Block
    let styles: ReadingStyles

    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        switch block.kind {
        case .paragraph:
            Text(styled(styles.body)).typeStyle(styles.body)
        case .heading:
            Text(styled(styles.heading)).typeStyle(styles.heading).accessibilityAddTraits(.isHeader)
        case .numbered(let number):
            listItem("\(number).")
        case .bullet:
            listItem("•")
        case .quote:
            Text(styled(styles.body, italic: true))
                .typeStyle(styles.body)
                .padding(.leading, 15)
                .overlay(alignment: .leading) {
                    Capsule().fill(Palette.accent).frame(width: 3)
                }
        }
    }

    private func listItem(_ marker: String) -> some View {
        HStack(alignment: .firstTextBaseline, spacing: 12) {
            Text(marker)
                .typeStyle(styles.number)
                .foregroundStyle(Palette.accent)
                .frame(minWidth: 18, alignment: .leading)
            Text(styled(styles.body)).typeStyle(styles.body)
        }
        .accessibilityElement(children: .combine)
    }

    // Joins the core's bold and italic runs into one text.
    private func styled(_ style: TypeStyle, italic: Bool = false) -> AttributedString {
        block.spans.reduce(into: AttributedString()) { text, span in
            var run = AttributedString(span.text)
            run.font = Font(style.font(typeSize, bold: span.bold, italic: span.italic || italic))
            text += run
        }
    }
}

private extension Block {
    var isListItem: Bool {
        switch kind {
        case .numbered, .bullet: true
        default: false
        }
    }
}

private struct ReadingsSection: View {
    let readings: [Reading]

    var body: some View {
        VStack(alignment: .leading, spacing: 12) {
            Text("Readings")
                .typeStyle(.section)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
            WrappingRow(spacing: 8) {
                ForEach(Array(readings.enumerated()), id: \.offset) { _, reading in
                    HStack(spacing: 8) {
                        Icon(.book, size: 16)
                        Text("\(reading.book) \(String(reading.chapter))")
                            .typeStyle(.section)
                            .foregroundStyle(Palette.text)
                    }
                    .padding(.leading, 12)
                    .padding(.trailing, 16)
                    .frame(minHeight: 38)
                    .background(Palette.verseCard, in: .capsule)
                }
            }
            Text("Read these in your own Bible.")
                .typeStyle(.caption)
                .foregroundStyle(Palette.muted)
        }
    }
}

private struct PrayerCard: View {
    let points: [String]
    let styles: ReadingStyles

    @ScaledMetric(relativeTo: .footnote) private var badge = 28.0

    var body: some View {
        VStack(alignment: .leading, spacing: 14) {
            IconHeading(icon: .candle, text: "Prayer", style: .section, color: Palette.text)
            ForEach(Array(points.enumerated()), id: \.offset) { index, point in
                HStack(alignment: .firstTextBaseline, spacing: 12) {
                    Text("\(index + 1)")
                        .typeStyle(.captionBold)
                        .foregroundStyle(Palette.accent)
                        .frame(width: badge)
                        .background { Circle().fill(Palette.accentTint).frame(width: badge, height: badge) }
                    Text(point)
                        .typeStyle(styles.body)
                        .foregroundStyle(Palette.text)
                }
                .accessibilityElement(children: .combine)
            }
        }
        .padding(20)
        .cardBackground()
    }
}

private struct BlessingPanel: View {
    let blessing: String
    let author: String
    let styles: ReadingStyles

    @Environment(\.colorScheme) private var colorScheme

    var body: some View {
        VStack(spacing: 0) {
            Circle()
                .fill(Palette.sunGold)
                .frame(width: 22, height: 22)
                .background { Circle().fill(Palette.sunGold.opacity(0.22)).padding(-6) }
                .shadow(color: Palette.sunHaze.opacity(0.5), radius: 12)
                .padding(.bottom, 18)
                .accessibilityHidden(true)
            // Some devotionals have no blessing. Those show only the author.
            if !blessing.isEmpty {
                Text("Blessing")
                    .typeStyle(.label)
                    .foregroundStyle(Palette.headerMuted)
                    .accessibilityAddTraits(.isHeader)
                Text(blessing)
                    .typeStyle(styles.blessing)
                    .foregroundStyle(Palette.text)
                    .padding(.top, 8)
                    .padding(.bottom, 20)
            }
            Text(author).typeStyle(.author).foregroundStyle(Palette.text)
            Text("God's Embassy").typeStyle(.detail).foregroundStyle(Palette.headerMuted)
        }
        .multilineTextAlignment(.center)
        .frame(maxWidth: .infinity)
        .padding(.horizontal, 22)
        .padding(.vertical, 28)
        .background {
            AngledGradient(gradient: Palette.blessing(dark: colorScheme == .dark))
                .clipShape(.rect(cornerRadius: 24))
        }
    }
}

struct PageFooter: View {
    var body: some View {
        VStack(spacing: 0) {
            Text("Every devotional is saved on this phone, so you can read without a connection.")
                .typeStyle(.caption)
                .foregroundStyle(Palette.muted)
                .padding(.bottom, 32)
            Text("Selah").typeStyle(.footerName).foregroundStyle(Palette.text)
            Text("A daily devotional from God's Embassy")
                .typeStyle(.caption)
                .foregroundStyle(Palette.muted)
        }
        .multilineTextAlignment(.center)
        .frame(maxWidth: .infinity)
    }
}
