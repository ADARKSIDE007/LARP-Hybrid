# LARP RDNA4 Hybrid — experimental 0.1
Base: supplied LARP v1.1.2 archive. Decoder from supplied Victory RDNA4 archive.
Integrated: AVX2/SSE decoder, scalar fallback, BC7 dictionary correction. Identical binary tables verified. Preserved LARP decoder identity and included dictionary mode in decoded-store identity. Environment switches renamed LARP_BCPACK_SCALAR and LARP_BC7_DICTIONARY (1 enables corrected dictionary by default; 0 selects old mode except entry zero).
Not integrated: PR185 (absent in supplied tag), adaptive VRAM, shader load optimizations, queue changes. Existing LARP RT and frame pacing preserved. No compilation or runtime validation in preparation environment. No game files added. Existing upstream GPL license retained.
Build: bash build-linux.sh. Uses existing Xmem MSVC SDK and LLVM tools. Output target/x86_64-pc-windows-msvc/release/larp.exe. Runtime dependencies from matching LARP Linux release required; do not replace Victory executable. Run decoder tests on Linux: cargo test --locked --release -p larp-formats --lib bcpack (native host). Keep separate cache and saves.

## Validation

Successfully compiled on Linux Mint using LLVM and the MSVC target.
BCPack tests: 20 passed, 2 ignored.
Runtime tested on Ryzen 7 5700X and Radeon RX 9060 XT 16 GB.
Performance improvements are not guaranteed.

## Hybrid v0.2.0

- Retains v0.1.0 BCPack optimizations.
- Integrates LARP PR #185 by kirksw.
- Adds optional adaptive VRAM margin management inspired by
  Victory X-Mem PR #356 by tommiehansen.
- Enable with LARP_ADAPTIVE_VRAM=1.
- Disable with LARP_ADAPTIVE_VRAM=0 (default).
- Successfully compiled and runtime tested on AMD RDNA4.
- Experimental release; controlled benchmarks are still required.
