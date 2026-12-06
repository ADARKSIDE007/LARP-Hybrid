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

## Performance and testing

### Test environment

| Component | Specification |
|---|---|
| CPU | AMD Ryzen 7 5700X |
| GPU | AMD Radeon RX 9060 XT 16 GB (RDNA4) |
| RAM | 16 GB DDR4 3000 MHz |
| Motherboard | MSI MPG B550 Gaming Plus |
| OS | Linux Mint 22.3 |
| Graphics driver | Mesa RADV 25.2.8 |
| Compatibility layer | GE-Proton 11-16 |
| Swap | 32 GiB |
| Output resolution | 2560x1440 (1440p) |
| Upscaler | FSR 75% |
| Internal resolution | Approximately 1920x1080 |
| Target base FPS | 30 |
| Frame Generation | MVFG 2x / 4x |
| FSR version | 4.1.2 |
| Ray tracing | Active |
| Graphics API | DirectX 12 via VKD3D-Proton |
| Display mode | Borderless |
| GPU architecture | AMD RDNA4 |
| Render scale | 75% per dimension |
| Internal pixel count | 56.25% of native resolution (nominal) |
| Pipeline cache | Previously populated and reused |

### Automated tests

- v0.1.0: successful release compilation.
- BCPack: 20 tests passed, 0 failed, 2 ignored.
- AVX2/SSE acceleration with scalar fallback.
- v0.2.0: successful release compilation.
- Both versions tested during gameplay on RDNA4.
- Adaptive VRAM tested enabled and disabled.
- Release executable integrity verified with SHA-256.

Full GPU regression testing remains pending.

### Gameplay results

Test date: December 6, 2026.

| Version / configuration | Logged renderer FPS | Frame Generation | Projected FPS with FG |
|---|---:|---:|---:|
| v0.1 - Faulty HDD present | 20.94 | MVFG 4x | 83.76 |
| v0.1 - Faulty HDD removed | 21.64 | MVFG 4x | 86.56 |
| **v0.1 - Recommended** | **28.24** | **MVFG 2x** | **56.48** |
| v0.2 - Adaptive OFF | 26.61 | MVFG 2x | 53.22 |
| v0.2 - Adaptive ON | 24.87 | MVFG 2x | 49.74 |

Projected FPS assumes the renderer metric represents
base frames and multiplies it by the configured FG factor.
This assumption has not yet been independently validated.

Projected FPS is NOT measured display FPS.

### Renderer FPS comparison

    v0.1 FG4x faulty HDD  20.94  #####################
    v0.1 FG4x no bad HDD  21.64  ######################
    v0.1 FG2x             28.24  ############################
    v0.2 Adaptive OFF     26.61  ###########################
    v0.2 Adaptive ON      24.87  #########################

### Frame-time results

Lower is better.

| Configuration | Mean frame time | Log samples |
|---|---:|---:|
| v0.1 FG4x faulty HDD | 50.20 ms | 276 |
| v0.1 FG4x no bad HDD | 49.43 ms | 111 |
| v0.1 FG2x | 35.64 ms | 89 |
| v0.2 Adaptive OFF | 39.77 ms | 237 |
| v0.2 Adaptive ON | 42.56 ms | 129 |

### Adaptive VRAM comparison

| Metric | Adaptive OFF | Adaptive ON |
|---|---:|---:|
| Mean renderer FPS | 26.61 | 24.87 |
| Mean frame time | 39.77 ms | 42.56 ms |
| Mean interval P95 | 46.71 ms | 49.53 ms |
| Mean interval P99 | 57.87 ms | 63.26 ms |

Adaptive VRAM was successfully activated and increased
its additional safety margin from 256 MiB to 1024 MiB
in response to low process memory headroom.

No measured FPS improvement was demonstrated by
Adaptive VRAM in these particular sessions.

### Methodology and limitations

- Results extracted from five gameplay logs.
- Arithmetic means of renderer samples with more
  than 1,000 draws per frame.
- P95 and P99 are means of interval percentiles,
  not global session percentiles.
- Final displayed FPS was not independently measured.
- Gameplay routes, duration, cache conditions and
  scene complexity were not identical.
- Memory paging and frame-time spikes were observed.
- A faulty secondary HDD affected early testing.
- No controlled benchmark against original LARP
  v1.1.2 has been completed.
- Results do not prove a causal performance gain
  from any individual optimization.
- NVIDIA, Intel and other AMD architectures remain
  independently unvalidated.

### Recommended configuration for initial testing

- LARP Hybrid v0.1.0.
- 2560x1440 output resolution.
- FSR scale 0.75.
- MVFG 2x.
- Target base frame rate: 30 FPS.

Hybrid v0.2.0 remains experimental.
Adaptive VRAM is disabled by default.

---

## Testes e desempenho (PT-BR)

Testes realizados em 6 de dezembro de 2026,
utilizando Ryzen 7 5700X, RX 9060 XT 16 GB,
16 GB DDR4 3000 MHz, Linux Mint 22.3,
Mesa RADV 25.2.8 e GE-Proton 11-16.

Resolucao de saida: 2560x1440.
FSR: 75%.
Meta de FPS base: 30.

### Resultados de gameplay

| Versao / configuracao | FPS do renderer | Frame Generation | FPS projetado com FG |
|---|---:|---:|---:|
| v0.1 - Com HD defeituoso | 20,94 | 4x | 83,76 |
| v0.1 - Sem HD defeituoso | 21,64 | 4x | 86,56 |
| **v0.1 - Recomendada** | **28,24** | **2x** | **56,48** |
| v0.2 - Adaptive OFF | 26,61 | 2x | 53,22 |
| v0.2 - Adaptive ON | 24,87 | 2x | 49,74 |

O FPS do renderer foi extraido diretamente dos logs.

O FPS projetado com Frame Generation considera
a hipotese de que o FPS registrado corresponde
aos quadros base, multiplicando esse valor pelo
fator de geracao configurado.

Essa hipotese ainda precisa de validacao independente.

Os valores projetados NAO representam medicoes
diretas dos quadros exibidos no monitor.

### Testes automatizados

- BCPack: 20 testes aprovados.
- Nenhum teste reprovado.
- Dois testes ignorados.
- Ambas as versoes compiladas com sucesso.
- Ambas testadas em gameplay na arquitetura RDNA4.
- Integridade dos executaveis verificada por SHA-256.

### Conclusao

A v0.1 com MVFG 2x apresentou o maior FPS medio
registrado entre as sessoes analisadas.

O gerenciamento adaptativo de VRAM da v0.2
funcionou, mas nao apresentou ganho de FPS
comprovado nessas sessoes.

Os testes foram exploratorios, sem percursos
e condicoes identicas. Nao constituem um
benchmark controlado contra o LARP original.

A v0.1.0 permanece recomendada para testes iniciais.
A v0.2.0 permanece experimental.

Testes e contribuicoes da comunidade sao bem-vindos.

---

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

## Contributors and acknowledgements / Créditos e agradecimentos

LARP Hybrid is an unofficial derivative of LARP incorporating selected
optimizations from Victory X-Mem.

### Original projects / Projetos originais

- [gamingwithhomie](https://github.com/gamingwithhomie) — Original [LARP project](https://github.com/gamingwithhomie/larp).
- [lobomfz](https://github.com/lobomfz) — Original [Victory X-Mem project](https://github.com/lobomfz/VIctory-xmem).

### Individual contributions / Contribuições individuais

| Contributor | Contribution | Hybrid version |
|---|---|---|
| [lucamzanon](https://github.com/lucamzanon) | BCPack AVX2/SSE decoder optimizations — [Victory X-Mem PR #363](https://github.com/lobomfz/VIctory-xmem/pull/363) | v0.1.0 and v0.2.0 |
| [kirksw](https://github.com/kirksw) | CPU and GPU submission optimizations — [LARP PR #185](https://github.com/gamingwithhomie/larp/pull/185) | v0.2.0 |
| [tommiehansen](https://github.com/tommiehansen) | Inspiration for adaptive VRAM management — [Victory X-Mem PR #356](https://github.com/lobomfz/VIctory-xmem/pull/356) | v0.2.0 |
| [rafaelprimo14-ctrl](https://github.com/rafaelprimo14-ctrl) | Hybrid integration, adaptation, compilation, testing and maintenance | v0.1.0 and v0.2.0 |

### Additional acknowledgements / Agradecimentos adicionais

Special thanks to all original developers, maintainers, contributors
and community testers of both projects.

LARP Hybrid does not claim authorship of the original projects or
their contributors' work.

Todos os créditos e direitos autorais originais são preservados.
O LARP Hybrid é uma integração independente e não possui vínculo
oficial com os projetos originais.

- [LARP contributors](https://github.com/gamingwithhomie/larp/graphs/contributors)
- [Victory X-Mem contributors](https://github.com/lobomfz/VIctory-xmem/graphs/contributors)
- [Detailed credits / Créditos detalhados](CREDITS.md)

