import SwiftUI

// Sunday to Saturday, with today in gold, and the button for the calendar.
// Sits on Today, over the edge of the sky.
struct WeekStrip: View {
    let week: [CalendarDay]
    let onPick: (String) -> Void
    let onOpenCalendar: () -> Void

    var body: some View {
        HStack(spacing: 4) {
            HStack(spacing: 0) {
                ForEach(week, id: \.date) { day in
                    // Today is already on the page, so only the other days open.
                    DayButton(day: day, enabled: day.canOpen && !day.isToday, onPick: onPick) {
                        VStack(spacing: 4) {
                            Text(Day.shortWeekday(day.date).prefix(1))
                                .typeStyle(.weekday)
                                .foregroundStyle(Palette.muted)
                            DayNumber(day: day, size: 38)
                        }
                        .padding(.vertical, 2)
                    }
                }
            }
            .accessibilityElement(children: .contain)
            .accessibilityLabel("This week")
            Rectangle().fill(Palette.hairline).frame(width: 1, height: 36)
            CalendarButton(action: onOpenCalendar)
        }
        .padding(EdgeInsets(top: 10, leading: 8, bottom: 10, trailing: 6))
        .cardBackground()
        // Seven days share the width, so past this size they would no longer fit.
        .dynamicTypeSize(...DynamicTypeSize.xxxLarge)
    }
}

struct CalendarButton: View {
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Image(systemName: "calendar")
                .font(.system(size: 19, weight: .medium))
                .frame(width: 44, height: 44)
                .contentShape(.rect)
        }
        .foregroundStyle(Palette.accent)
        .accessibilityLabel("Choose a date")
    }
}

// One day in the calendar, with a dot when there is a devotional to open.
struct CalendarCell: View {
    let day: CalendarDay
    let onPick: (String) -> Void

    var body: some View {
        DayButton(day: day, enabled: day.canOpen, onPick: onPick) {
            DayNumber(day: day, size: 40)
                .overlay(alignment: .bottom) {
                    if day.canOpen, !day.isToday {
                        Circle().fill(Palette.accent).frame(width: 5, height: 5).padding(.bottom, 1)
                    }
                }
                .padding(.vertical, 4)
        }
    }
}

// Every day that can't be opened looks and reads the same, whatever the reason.
private struct DayButton<Label: View>: View {
    let day: CalendarDay
    let enabled: Bool
    let onPick: (String) -> Void
    @ViewBuilder let label: Label

    var body: some View {
        Button { onPick(day.date) } label: {
            label.frame(maxWidth: .infinity, minHeight: 44).contentShape(.rect)
        }
        .buttonStyle(DayButtonStyle())
        .disabled(!enabled)
        .opacity(day.canOpen || day.isToday ? 1 : 0.4)
        .accessibilityLabel(day.spoken)
    }
}

// Unlike the built-in styles, this doesn't fade a disabled button. Today is one, and stays bright.
private struct DayButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label.opacity(configuration.isPressed ? 0.5 : 1)
    }
}

private struct DayNumber: View {
    let day: CalendarDay
    let size: CGFloat

    var body: some View {
        Text(Day.number(day.date))
            .typeStyle(day.isToday ? .button : .dayNumber)
            .foregroundStyle(day.isToday ? Palette.onSunGold : Palette.text)
            .lineLimit(1)
            .minimumScaleFactor(0.6)
            .frame(width: size, height: size)
            .background {
                if day.isToday {
                    Circle().fill(Palette.sunGold)
                        .background { Circle().fill(Palette.sunGold.opacity(0.22)).padding(-4) }
                }
            }
    }
}
