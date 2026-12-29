#!/usr/bin/env bash
# Builds the Rust core for iPhone and simulator, then writes the Swift glue code.
# Run it before building the app in Xcode, and again after changing crates/core or apps/api-url.txt.
set -euo pipefail

ios_dir="$(cd "$(dirname "$0")" && pwd)"
cd "$ios_dir/../.."

export IPHONEOS_DEPLOYMENT_TARGET=17.0
target_dir="${CARGO_TARGET_DIR:-target}"
out="$ios_dir/build"
lib=libselah_core.a

# The server's address stays out of this public repo. Without it the app works but never syncs.
api_url=""
if [ -f apps/api-url.txt ]; then
  api_url=$(tr -d '[:space:]' < apps/api-url.txt)
  if ! [[ $api_url =~ ^(https://|http://localhost:)[^/]+/?$ ]]; then
    echo "apps/api-url.txt must hold only the server's address, starting with https://" >&2
    exit 1
  fi
else
  echo "No apps/api-url.txt, so this build won't sync. See README.md." >&2
fi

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
# Xcode puts everything in this folder into the app.
if [ -n "$api_url" ]; then printf '%s' "$api_url" > "$out/generated/api-url.txt"; fi
cp "$out/bindings/selah_coreFFI.h" "$out/headers/"
cp "$out/bindings/selah_coreFFI.modulemap" "$out/headers/module.modulemap"

xcodebuild -create-xcframework \
  -library "$target_dir/aarch64-apple-ios/release/$lib" -headers "$out/headers" \
  -library "$out/simulator/$lib" -headers "$out/headers" \
  -output "$out/SelahCore.xcframework"
