#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd -P)"
cd "${1:?Supply the extracted EasyTier source folder}"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$PWD/target}"
export CARGO_INCREMENTAL=0 CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=8
export IPHONEOS_DEPLOYMENT_TARGET=16.4
export CFLAGS_aarch64_apple_ios="-target arm64-apple-ios16.4 -miphoneos-version-min=16.4"
export CXXFLAGS_aarch64_apple_ios="$CFLAGS_aarch64_apple_ios"
export BINDGEN_EXTRA_CLANG_ARGS_aarch64_apple_ios="-isysroot $(xcrun --sdk iphoneos --show-sdk-path) -target arm64-apple-ios16.4"
cargo +stable rustc --locked -p easytier-ffi --lib --target aarch64-apple-ios --release --crate-type staticlib --jobs "${JOBS:-4}"
lib="$CARGO_TARGET_DIR/aarch64-apple-ios/release/libeasytier_ffi.a"
bash "$root/scripts/check-ios-minimum.sh" "$lib" 2
printf 'Library %s\n' "$lib"
