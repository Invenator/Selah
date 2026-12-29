import SwiftUI

// A month to pick a day from. It never turns past this month, and turns back only as far as
// the first devotional.
struct CalendarSheet: View {
    let opened: OpenedDays
    let onPick: (String) -> Void

    @State private var month: String

    init(opened: OpenedDays, onPick: @escaping (String) -> Void) {
        self.opened = opened
        self.onPick = onPick
        _month = State(initialValue: opened.thisMonth)
    }

    var body: some View {
        BottomSheet(title: Day.writtenMonth(month), titleStyle: .footerName) {
            Grid(horizontalSpacing: 0, verticalSpacing: 0) {
                GridRow {
                    ForEach(opened.week, id: \.date) { day in
                        Text(Day.shortWeekday(day.date).prefix(1))
                            .typeStyle(.weekday)
                            .foregroundStyle(Palette.muted)
                            .frame(maxWidth: .infinity)
                    }
                }
                .accessibilityHidden(true) // each day already says its own weekday
                ForEach(Array(opened.weeks(of: month).enumerated()), id: \.offset) { _, week in
                    GridRow {
                        ForEach(Array(week.enumerated()), id: \.offset) { _, day in
                            if let day {
                                CalendarCell(day: day, onPick: onPick)
                            } else {
                                Color.clear.frame(height: 1).accessibilityHidden(true)
                            }
                        }
                    }
                }
            }
            .dynamicTypeSize(...DynamicTypeSize.xxxLarge) // seven days share the width
            .padding(.top, 14)
            // Only there when an earlier month has something to open.
            if opened.firstMonth < opened.thisMonth {
                HStack {
                    turnButton("Previous month", "chevron.left", by: -1, enabled: month > opened.firstMonth)
                    Spacer()
                    turnButton("Next month", "chevron.right", by: 31, enabled: month < opened.thisMonth)
                }
                .padding(.top, 8)
            }
            Text("A dot means a devotional is there. Every one reads offline.")
                .typeStyle(.caption)
                .foregroundStyle(Palette.muted)
                .padding(.top, 8)
        }
    }

    // From the first of a month, a day back or 31 days on always lands in the next month over.
    private func turnButton(_ label: LocalizedStringKey, _ symbol: String, by days: Int, enabled: Bool) -> some View {
        RoundButton(label, symbol: symbol) {
            month = Day.moved("\(month)-01", by: days).map(Day.month) ?? month
            AccessibilityNotification.Announcement(Day.writtenMonth(month)).post()
        }
        .disabled(!enabled)
        .opacity(enabled ? 1 : 0.4)
    }
}
