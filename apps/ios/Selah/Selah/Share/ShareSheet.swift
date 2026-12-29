import SwiftUI

// Shows the very picture that will be sent, before the iPhone's own share sheet opens.
struct ShareSheet: View {
    @State private var model: ShareModel

    init(date: String) {
        _model = State(initialValue: ShareModel(date: date))
    }

    var body: some View {
        BottomSheet(title: "Share") {
            switch model.state {
            case .failed:
                ErrorCard { Task { await model.prepare() } }.padding(.top, 16)
            case .preparing:
                preview(nil)
            case .ready(let shared):
                preview(shared)
            }
        }
        .task { await model.prepare() }
    }

    @ViewBuilder
    private func preview(_ shared: SharedDevotional?) -> some View {
        Text("This is what people will receive.").typeStyle(.note).foregroundStyle(Palette.muted)
        // Holds the picture's place while it is drawn, so the sheet doesn't jump.
        ZStack {
            Palette.verseCard
            if let shared {
                Image(uiImage: shared.picture).resizable().accessibilityLabel(shared.text)
            }
        }
        .aspectRatio(1, contentMode: .fit)
        .clipShape(.rect(cornerRadius: 28))
        .shadow(color: Palette.shadow.opacity(0.22), radius: 20, y: 18)
        .frame(maxWidth: SharePicture.side)
        .frame(maxWidth: .infinity)
        .padding(.top, 24)
        Text("Shared as a square picture with the key verse.")
            .typeStyle(.caption)
            .foregroundStyle(Palette.muted)
            .multilineTextAlignment(.center)
            .frame(maxWidth: .infinity)
            .padding(.top, 28)
        Group {
            if let shared {
                ShareLink(
                    item: shared,
                    subject: Text(shared.title), // used by email apps
                    message: Text(shared.text),
                    preview: SharePreview(shared.title, image: Image(uiImage: shared.picture))
                ) { label }
            } else {
                Button {} label: { label }.disabled(true).opacity(0.5)
            }
        }
        .buttonStyle(PrimaryButtonStyle())
        .padding(.top, 20)
    }

    private var label: some View {
        Label("Share", systemImage: "square.and.arrow.up")
    }
}
