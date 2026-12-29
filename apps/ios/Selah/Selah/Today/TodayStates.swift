import SwiftUI

// What Today shows when there is no devotional to read. The wording matches Android.

struct EmptyCard: View {
    // Set only when yesterday's devotional is saved. Without it, the card doesn't promise one.
    let onReadYesterday: (() -> Void)?

    var body: some View {
        StateCard(
            title: "Today's devotional isn't here yet",
            message: onReadYesterday == nil
                ? "It usually arrives early in the morning."
                : "It usually arrives early in the morning. Yesterday's is ready to read while you wait."
        ) {
            RisingSun()
        } actions: {
            if let onReadYesterday {
                Button("Read yesterday's devotional", action: onReadYesterday)
            }
        }
    }
}

struct ErrorCard: View {
    let onRetry: () -> Void
    // Only on Today: the way to everything already saved.
    var onReadPast: (() -> Void)?

    var body: some View {
        StateCard(
            title: "We couldn't get new devotionals",
            message: "Check your connection and try again. Everything saved on this phone still opens."
        ) {
            Icon(.sync, size: 26)
                .padding(15)
                .background(Palette.accentTint, in: .circle)
        } actions: {
            Button("Try again", action: onRetry)
            if let onReadPast {
                Button(action: onReadPast) {
                    Text("Read past devotionals").typeStyle(.button).frame(minHeight: 44)
                }
                .buttonStyle(.plain)
                .foregroundStyle(Palette.accent)
                .padding(.top, 8)
            }
        }
    }
}

private struct StateCard<Picture: View, Actions: View>: View {
    let title: LocalizedStringKey
    let message: LocalizedStringKey
    @ViewBuilder let picture: Picture
    @ViewBuilder let actions: Actions

    var body: some View {
        VStack(spacing: 0) {
            picture.accessibilityHidden(true)
            Text(title)
                .typeStyle(.cardTitle)
                .foregroundStyle(Palette.text)
                .accessibilityAddTraits(.isHeader)
                .padding(.top, 12)
            Text(message)
                .typeStyle(.note)
                .foregroundStyle(Palette.muted)
                .padding(.top, 8)
            actions
                .buttonStyle(PrimaryButtonStyle())
                .padding(.top, 22)
        }
        .multilineTextAlignment(.center)
        .frame(maxWidth: .infinity)
        .padding(.horizontal, 24)
        .padding(.vertical, 28)
        .cardBackground()
    }
}

// A small sun just coming up over the horizon.
private struct RisingSun: View {
    var body: some View {
        ZStack(alignment: .top) {
            Circle()
                .fill(Palette.sunGold)
                .frame(width: 40, height: 40)
                .background { Circle().fill(Palette.sunGold.opacity(0.18)).padding(-8) }
                .padding(.top, 24)
                .frame(width: 64, height: 46, alignment: .top)
                .clipped()
            Capsule()
                .fill(Palette.outline)
                .frame(width: 64, height: 2)
                .padding(.top, 46)
        }
        .frame(width: 64, height: 64, alignment: .top)
    }
}
