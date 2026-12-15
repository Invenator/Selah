import SwiftUI

struct ContentView: View {
    var body: some View {
        // greeting() comes from the Rust core (crates/core).
        Text(greeting())
            .multilineTextAlignment(.center)
            .padding()
    }
}

#Preview {
    ContentView()
}
