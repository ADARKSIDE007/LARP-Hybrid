#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
export PATH="$HOME/victory-deps/bin:$HOME/.cargo/bin:$PATH"
sdk=${MSVC_SDK:-$HOME/VIctory-xmem-RDNA4/deps/msvc}
[[ -d "$sdk/VC" ]] || { echo "MSVC SDK ausente: $sdk"; exit 1; }
[[ "$sdk" != *[[:space:]]* ]] || { echo 'Use caminho SDK sem espaços'; exit 1; }
export CARGO_TARGET_X86_64_PC_WINDOWS_MSVC_LINKER=lld-link
export CARGO_TARGET_X86_64_PC_WINDOWS_MSVC_RUSTFLAGS="-C target-cpu=x86-64-v3 -Clink-arg=/winsysroot:$sdk"
export CC_x86_64_pc_windows_msvc=clang-cl CXX_x86_64_pc_windows_msvc=clang-cl AR_x86_64_pc_windows_msvc=llvm-lib
export CFLAGS_x86_64_pc_windows_msvc="--target=x86_64-pc-windows-msvc -winsysroot $sdk"
export CXXFLAGS_x86_64_pc_windows_msvc="$CFLAGS_x86_64_pc_windows_msvc"
cargo build --locked --release --target x86_64-pc-windows-msvc -p larp -j "${JOBS:-4}"
