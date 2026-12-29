import SwiftUI

// Small pieces that more than one screen uses.

// An icon from Assets.xcassets/Icons that grows with the text beside it.
struct Icon: View {
    private let image: ImageResource
    @ScaledMetric private var size: CGFloat

    init(_ image: ImageResource, size: CGFloat) {
        self.image = image
        _size = ScaledMetric(wrappedValue: size)
    }

    var body: some View {
        Image(image)
            .resizable()
            .frame(width: size, height: size)
            .foregroundStyle(Palette.accent)
            .accessibilityHidden(true)
    }
}

struct IconHeading: View {
    let icon: ImageResource
    let text: LocalizedStringKey
    let style: TypeStyle
    let color: Color

    var body: some View {
        HStack(spacing: 8) {
            Icon(icon, size: 18)
            Text(text).typeStyle(style).foregroundStyle(color).accessibilityAddTraits(.isHeader)
        }
    }
}

struct PrimaryButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .typeStyle(.button)
            .multilineTextAlignment(.center)
            .foregroundStyle(Palette.onAccent)
            .padding(.horizontal, 20)
            .padding(.vertical, 8)
            .frame(maxWidth: .infinity, minHeight: 52)
            .background(Palette.accent, in: .rect(cornerRadius: 16))
            .opacity(configuration.isPressed ? 0.8 : 1)
    }
}

extension View {
    // A white (or dusk) card with the design's soft, warm shadow.
    func cardBackground() -> some View {
        frame(maxWidth: .infinity, alignment: .leading)
            .background {
                RoundedRectangle(cornerRadius: 24)
                    .fill(Palette.card)
                    .shadow(color: Palette.shadow.opacity(0.06), radius: 1, y: 1)
                    .shadow(color: Palette.shadow.opacity(0.1), radius: 15, y: 10)
            }
    }
}

// Lays items side by side and starts a new line when they don't fit.
struct WrappingRow: Layout {
    let spacing: CGFloat

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        place(subviews, width: proposal.width ?? .infinity).size
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        for (subview, frame) in zip(subviews, place(subviews, width: bounds.width).frames) {
            subview.place(
                at: CGPoint(x: bounds.minX + frame.minX, y: bounds.minY + frame.minY),
                proposal: ProposedViewSize(frame.size)
            )
        }
    }

    private func place(_ subviews: Subviews, width: CGFloat) -> (frames: [CGRect], size: CGSize) {
        var frames: [CGRect] = []
        var (x, y, lineHeight, widest): (CGFloat, CGFloat, CGFloat, CGFloat) = (0, 0, 0, 0)
        for subview in subviews {
            let size = subview.sizeThatFits(ProposedViewSize(width: width, height: nil))
            if x > 0, x + size.width > width {
                (x, y, lineHeight) = (0, y + lineHeight + spacing, 0)
            }
            frames.append(CGRect(origin: CGPoint(x: x, y: y), size: size))
            x += size.width + spacing
            lineHeight = max(lineHeight, size.height)
            widest = max(widest, x - spacing)
        }
        return (frames, CGSize(width: widest, height: y + lineHeight))
    }
}
