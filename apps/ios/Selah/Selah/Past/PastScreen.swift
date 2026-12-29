import SwiftUI

// Every opened devotional, newest first, grouped by month.
struct PastScreen: View {
    let state: PastState
    let onRetry: () -> Void
    let onOpenDay: (String) -> Void
    let onOpenCalendar: () -> Void

    var body: some View {
        BarPage(title: "Past") { edges in
            LazyVStack(alignment: .leading, spacing: 10) {
                VStack(alignment: .leading, spacing: 4) {
                    Text("Past")
                        .typeStyle(.pageTitle)
                        .foregroundStyle(Palette.text)
                        .accessibilityAddTraits(.isHeader)
                    Text("Every devotional, newest first.")
                        .typeStyle(.note)
                        .foregroundStyle(Palette.muted)
                }
                switch state {
                case .loading:
                    ProgressView().frame(maxWidth: .infinity).padding(.top, 40)
                case .failed:
                    ErrorCard(onRetry: onRetry).padding(.top, 14)
                case .ready(let opened):
                    list(opened)
                }
            }
            .pageColumn(edges)
        }
        .navigationTitle("Past")
        .toolbar {
            if case .ready = state {
                ToolbarItem(placement: .topBarTrailing) { CalendarButton(action: onOpenCalendar) }
            }
        }
    }

    @ViewBuilder
    private func list(_ opened: OpenedDays) -> some View {
        ForEach(opened.months, id: \.month) { month in
            Text(Day.writtenMonth(month.month))
                .typeStyle(.section)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
                .padding(.top, 10)
            ForEach(month.devotionals, id: \.date) { devotional in
                Button { onOpenDay(devotional.date) } label: {
                    PastRow(devotional: devotional, day: opened.day(devotional.date))
                }
                .buttonStyle(.plain)
            }
        }
        SavedNote(count: opened.devotionals.count)
    }
}

private struct PastRow: View {
    let devotional: Summary
    let day: CalendarDay

    @Environment(\.dynamicTypeSize) private var typeSize

    var body: some View {
        // With large text the badge moves under the title, which leaves the title more room.
        // At the largest sizes the day moves above it too.
        let badgeBelow = typeSize >= .xxxLarge
        let layout = typeSize.isAccessibilitySize
            ? AnyLayout(VStackLayout(alignment: .leading, spacing: 12))
            : AnyLayout(HStackLayout(spacing: 14))
        layout {
            DayCircle(day: day)
            VStack(alignment: .leading, spacing: 2) {
                Text(devotional.title).typeStyle(.button).foregroundStyle(Palette.text)
                Text(devotional.reference).typeStyle(.caption).foregroundStyle(Palette.muted)
                if day.isToday, badgeBelow { TodayBadge() }
            }
            .multilineTextAlignment(.leading)
            .frame(maxWidth: .infinity, alignment: .leading)
            if !day.isToday, !typeSize.isAccessibilitySize {
                Image(systemName: "chevron.right")
                    .font(.system(size: 13, weight: .semibold))
                    .foregroundStyle(Palette.outline)
                    .accessibilityHidden(true)
            } else if day.isToday, !badgeBelow {
                TodayBadge()
            }
        }
        .padding(12)
        .cardBackground()
        .contentShape(.rect(cornerRadius: 24))
        .accessibilityElement(children: .combine)
    }
}

private struct DayCircle: View {
    let day: CalendarDay

    @ScaledMetric(relativeTo: .body) private var size = 52.0

    var body: some View {
        VStack(spacing: 0) {
            Text(Day.shortWeekday(day.date))
                .typeStyle(.weekday)
                .foregroundStyle(day.isToday ? Palette.onSunGold : Palette.muted)
            Text(Day.number(day.date))
                .typeStyle(.name)
                .foregroundStyle(day.isToday ? Palette.onSunGold : Palette.text)
        }
        .frame(width: size, height: size)
        .background(day.isToday ? Palette.sunGold : Palette.dayTint, in: .circle)
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(day.spoken)
    }
}

private struct TodayBadge: View {
    var body: some View {
        Text("Today")
            .typeStyle(.weekday)
            .foregroundStyle(Palette.onSunGold)
            .padding(.horizontal, 10)
            .padding(.vertical, 4)
            .background(Palette.sunGold, in: .capsule)
            .accessibilityHidden(true) // the day circle already says today
    }
}

// The count covers opened devotionals only. With one it would read oddly, so it waits for two.
private struct SavedNote: View {
    let count: Int

    var body: some View {
        if count != 1 {
            HStack(spacing: 8) {
                if count > 0 {
                    Image(systemName: "checkmark")
                        .font(.system(size: 13, weight: .bold))
                        .foregroundStyle(Palette.doneTick)
                        .accessibilityHidden(true)
                }
                Text(count > 0 ? "All \(count) devotionals are saved on this phone." : "No devotionals yet.")
                    .typeStyle(.caption)
                    .foregroundStyle(Palette.muted)
            }
            .frame(maxWidth: .infinity)
            .padding(.top, 12)
        }
    }
}
