import CoreTransferable
import Observation
import OSLog
import SwiftUI
import UniformTypeIdentifiers

// What people receive: the picture as a file, and the core's text beside it.
struct SharedDevotional: Transferable {
    let date: String
    let title: String
    let text: String
    let picture: UIImage
    let png: Data

    static var transferRepresentation: some TransferRepresentation {
        DataRepresentation(exportedContentType: .png) { $0.png }
            .suggestedFileName { "selah-\($0.date).png" }
    }
}

enum ShareState {
    case preparing
    case ready(SharedDevotional)
    case failed
}

// Gets one devotional ready to send. Each open preview has its own.
@MainActor
@Observable
final class ShareModel {
    private(set) var state = ShareState.preparing

    private let date: String

    init(date: String) {
        self.date = date
    }

    func prepare() async {
        state = .preparing
        let (date, today) = (date, Day.today())
        do {
            // Both are missing only for a day that hasn't opened.
            let found = try await SelahLibrary.shared.use { library in
                (try library.devotional(date: date, today: today), try library.shareText(date: date, today: today))
            }
            if let devotional = found.0, let text = found.1,
               let picture = SharePicture.draw(devotional), let png = picture.pngData() {
                state = .ready(SharedDevotional(
                    date: date, title: devotional.title, text: text, picture: picture, png: png
                ))
                return
            }
            Self.log.error("There was nothing to share for \(date)")
        } catch {
            Self.log.error("Couldn't read the devotional to share for \(date): \(error)")
        }
        state = .failed
    }

    private static let log = Logger(subsystem: "org.godsembassy.selah", category: "share")
}
