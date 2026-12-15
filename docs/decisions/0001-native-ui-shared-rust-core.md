# 0001. Native screens over a shared Rust core

Date: 2026-12-12. Status: accepted (Greatness and David).

**Decision:** SwiftUI and Jetpack Compose for screens. One Rust core, connected with UniFFI, holds data, offline storage and "which devotional is today".

**Why:** Native screens give the most refined feel. Rust holds the logic we write only once. Rust alone does not make the app faster; speed comes from native UI, offline storage and few dependencies.

**Rejected:** Dioxus 0.7 (phone APIs still alpha, revisit later), Crux (breaking changes, more to learn), Tauri 2 (web-view feel).

**Cost:** Two UIs to build.
