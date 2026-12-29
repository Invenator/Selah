import SwiftUI

// A sheet that slides up over the page, as tall as what is in it. Swipe down, tap outside or
// tap the cross to close it.
struct BottomSheet<Content: View>: View {
    let title: String
    var titleStyle = TypeStyle.sheetTitle
    @ViewBuilder let content: Content

    @Environment(\.dismiss) private var dismiss
    @State private var height: CGFloat = 480

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 0) {
                HStack(spacing: 12) {
                    Text(title)
                        .typeStyle(titleStyle)
                        .foregroundStyle(Palette.text)
                        .accessibilityAddTraits(.isHeader)
                    Spacer(minLength: 0)
                    RoundButton("Close", symbol: "xmark") { dismiss() }
                }
                content
            }
            .padding(.horizontal, 20)
            .padding(.top, 18)
            .padding(.bottom, 4)
            .frame(maxWidth: 640)
            .frame(maxWidth: .infinity)
            .background {
                GeometryReader { sheet in
                    Color.clear.onChange(of: sheet.size.height, initial: true) { height = sheet.size.height }
                }
            }
        }
        .scrollBounceBehavior(.basedOnSize)
        .presentationDetents([.height(height)])
        .presentationDragIndicator(.visible)
        .presentationBackground(Palette.sheet)
    }
}

// A round icon button on a sheet.
struct RoundButton: View {
    let label: LocalizedStringKey
    let symbol: String
    let action: () -> Void

    init(_ label: LocalizedStringKey, symbol: String, action: @escaping () -> Void) {
        self.label = label
        self.symbol = symbol
        self.action = action
    }

    var body: some View {
        Button(action: action) {
            Image(systemName: symbol)
                .font(.system(size: 16, weight: .semibold))
                .frame(width: 44, height: 44)
                .background(Palette.verseCard, in: .circle)
                .contentShape(.circle)
        }
        .buttonStyle(.plain)
        .foregroundStyle(Palette.text)
        .accessibilityLabel(label)
    }
}
