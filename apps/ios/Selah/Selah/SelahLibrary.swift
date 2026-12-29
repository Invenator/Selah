import Foundation

// The one copy of the Rust core's library that the whole app shares.
// An actor runs one call at a time, away from the main thread, so storage never blocks the screen.
// If opening fails, nothing is kept, so the next call tries again.
actor SelahLibrary {
    static let shared = SelahLibrary()

    private var library: DevotionalLibrary?

    func use<Value: Sendable>(_ work: @Sendable (DevotionalLibrary) throws -> Value) throws -> Value {
        try work(try open())
    }

    private func open() throws -> DevotionalLibrary {
        if let library { return library }
        let folder = URL.applicationSupportDirectory
        // iOS doesn't create this folder for a new app.
        try FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        let opened = try DevotionalLibrary.open(folder: folder.path(percentEncoded: false))
        library = opened
        return opened
    }
}
