# LARP-Hybrid

Unofficial experimental community project based on LARP, incorporating selected optimizations from Victory X-Mem.

## Versions

| Version | Status | Features |
|---|---|---|
| v0.1.0 | Recommended for testing | Optimized BCPack AVX2/SSE decoder |
| v0.2.0 | Experimental | BCPack, LARP PR #185 and optional adaptive VRAM management |

## Features

- Optimized texture decompression.
- AVX2/SSE acceleration with scalar fallback.
- Linux and Proton compatibility.
- Existing LARP ray tracing and frame generation support.
- Experimental adaptive VRAM management in v0.2.0.

## Tested hardware

- AMD Ryzen 7 5700X
- AMD Radeon RX 9060 XT 16 GB
- 16 GB DDR4 RAM
- Linux Mint
- Proton and RADV

NVIDIA compatibility has not yet been independently validated.

## Installation

These releases are replacement executables, not standalone installers.

A compatible upstream LARP runtime and legally obtained game files are required.

1. Close LARP.
2. Back up the original bin/larp.exe.
3. Extract the selected Hybrid release.
4. Replace bin/larp.exe.
5. Launch using the existing LARP runtime.

## Adaptive VRAM

Available in v0.2.0 only.

Set LARP_ADAPTIVE_VRAM=1 to enable.
Set LARP_ADAPTIVE_VRAM=0 to disable.

## Performance

Performance improvements are experimental.
Controlled benchmarks are still required.

## Building

See build-linux.sh, HYBRID.md and the upstream documentation.

## Portugues

Projeto comunitario experimental baseado no LARP, com otimizacoes selecionadas do Victory X-Mem.

A versao v0.1.0 e recomendada inicialmente para testes.
A versao v0.2.0 inclui gerenciamento adaptativo experimental de VRAM.

Os executaveis exigem uma instalacao compativel do LARP.

## Credits

See [CREDITS.md](CREDITS.md).

## Upstream documentation

See [README-UPSTREAM.md](README-UPSTREAM.md).

## License

GNU GPL v3. See LICENSE and original third-party notices.

This project is unofficial and is not affiliated with the original game developers.
No proprietary game files are distributed.
