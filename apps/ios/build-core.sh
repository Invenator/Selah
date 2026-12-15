#!/usr/bin/env bash
# Builds the Rust core for iPhone and simulator, then writes the Swift glue code.
# Run it before building the app in Xcode, and again after changing crates/core.
set -euo pipefail

ios_dir="$(cd "$(dirname "$0")" && pwd)"
cd "$ios_dir/../.."

export IPHONEOS_DEPLOYMENT_TARGET=17.0
target_dir="${CARGO_TARGET_DIR:-target}"
out="$ios_dir/build"
lib=libselah_core.a

for target in aarch64-apple-ios aarch64-apple-ios-sim x86_64-apple-ios; do
  cargo build --release -p selah-core --target "$target"
done

rm -rf "$out/SelahCore.xcframework" "$out/generated" "$out/headers" "$out/simulator" "$out/bindings"
mkdir -p "$out/generated" "$out/headers" "$out/simulator"

# One simulator library that runs on both Apple silicon and Intel Macs.
lipo -create \
  "$target_dir/aarch64-apple-ios-sim/release/$lib" \
  "$target_dir/x86_64-apple-ios/release/$lib" \
  -output "$out/simulator/$lib"

cargo run -q -p selah-core --features bindgen --bin uniffi-bindgen -- \
  generate "$target_dir/aarch64-apple-ios/release/$lib" \
  --language swift --no-format --out-dir "$out/bindings"

cp "$out/bindings/selah_core.swift" "$out/generated/"
cp "$out/bindings/selah_coreFFI.h" "$out/headers/"
cp "$out/bindings/selah_coreFFI.modulemap" "$out/headers/module.modulemap"

xcodebuild -create-xcframework \
  -library "$target_dir/aarch64-apple-ios/release/$lib" -headers "$out/headers" \
  -library "$out/simulator/$lib" -headers "$out/headers" \
  -output "$out/SelahCore.xcframework"
