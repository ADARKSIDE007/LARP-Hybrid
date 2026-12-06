# LARP Hybrid


## 🚀 Instalação simplificada — LARP Hybrid Full v1.0

Com o objetivo de facilitar o acesso ao projeto, especialmente para usuários que possuem pouca ou nenhuma experiência com Linux, foi desenvolvido um instalador automatizado com interface gráfica moderna e intuitiva.

O instalador simplifica a configuração do ambiente, realiza o download dos componentes necessários, instala dependências disponíveis, identifica a placa de vídeo e permite localizar os arquivos do jogo, inclusive em partições do Windows.

### Principais funcionalidades

- Interface gráfica moderna e intuitiva.
- Instalação automatizada das dependências disponíveis.
- Download e configuração do GE-Proton.
- Detecção de GPUs AMD, NVIDIA e Intel.
- Suporte a arquivos do jogo no Linux ou Windows.
- Criação automática dos atalhos Jogar e Configurar.
- Verificação de integridade dos downloads.
- Menor necessidade de utilizar o terminal.

### 📥 Download

**[Baixar LARP Hybrid Full v1.0](https://github.com/ADARKSIDE007/LARP-Hybrid/releases/download/v1.0/LARP-Hybrid-Full-v1.0.zip)**

1. Baixe e extraia o arquivo ZIP.
2. Execute o arquivo `Instalar.sh`.
3. Selecione a pasta do jogo.
4. Clique em Instalar e Configurar.
5. Utilize o atalho criado para jogar.

A proposta é tornar a instalação mais acessível, permitindo que o usuário se preocupe menos com configurações técnicas e aproveite mais o jogo.

**Ambiente testado:** Linux Mint 22.3, Ryzen 7 5700X e AMD Radeon RX 9060 XT 16 GB.

**Observação:** alguns sistemas poderão exigir a instalação manual do UMU Launcher. Instalações em sistemas limpos e a compatibilidade com NVIDIA e Intel ainda não foram validadas.

---


Projeto comunitário, independente e experimental,
baseado no LARP, incorporando otimizações selecionadas
do Victory X-Mem.

O objetivo do projeto é aprimorar o desempenho,
a estabilidade e o gerenciamento de recursos durante
a execução, com foco inicial na arquitetura AMD RDNA4
em ambiente Linux.

## Versões disponíveis

| Versão | Situação | Principais alterações |
|---|---|---|
| v0.1.0 | Recomendada para testes | Decodificador BCPack otimizado com AVX2/SSE |
| v0.2.0 | Experimental | Otimizações BCPack, PR #185 do LARP e gerenciamento adaptativo de VRAM |

## Principais recursos

- Otimização da descompressão de texturas.
- Aceleração por instruções AVX2/SSE.
- Alternativa de processamento escalar.
- Compatibilidade testada com Linux e Proton.
- Preservação dos recursos de Ray Tracing do LARP.
- Preservação dos recursos de Frame Generation.
- Otimizações de processamento da CPU na v0.2.0.
- Gerenciamento adaptativo experimental de VRAM na v0.2.0.

## Ambiente de testes

### Hardware

| Componente | Especificação |
|---|---|
| Processador | AMD Ryzen 7 5700X |
| Placa de vídeo | AMD Radeon RX 9060 XT 16 GB |
| Arquitetura gráfica | AMD RDNA4 |
| Memória RAM | 16 GB DDR4 3000 MHz |
| Placa-mãe | MSI MPG B550 Gaming Plus |
| Memória virtual (Swap) | 32 GiB |

### Software

| Componente | Especificação |
|---|---|
| Sistema operacional | Linux Mint 22.3 |
| Driver gráfico | Mesa RADV 25.2.8 |
| Camada de compatibilidade | GE-Proton 11-16 |
| API gráfica | DirectX 12 via VKD3D-Proton |

### Configurações gráficas

| Configuração | Valor utilizado |
|---|---|
| Resolução de saída | 2560 × 1440 (QHD) |
| Resolução interna aproximada | 1920 × 1080 (Full HD) |
| Tecnologia de upscaling | AMD FSR |
| Versão do FSR | 4.1.2 |
| Escala de renderização | 75% |
| Quantidade nominal de pixels renderizados | 56,25% da resolução nativa |
| Meta de FPS base | 30 FPS |
| Frame Generation | MVFG 2x e 4x |
| Ray Tracing | Ativo |
| Modo de exibição | Janela sem bordas |
| Cache de pipelines | Previamente compilado e reaproveitado |

A escala de renderização de 75% corresponde a
75% de cada dimensão da resolução de saída.

Isso representa aproximadamente 56,25% da quantidade
de pixels da resolução nativa antes do upscaling.

## Resultados dos testes de desempenho

Testes realizados em 6 de dezembro de 2026.

### FPS registrado e projeção com Frame Generation

| Versão e configuração | FPS médio do renderer | Frame Generation | FPS projetado com FG |
|---|---:|---:|---:|
| v0.1.0 — Com HD defeituoso | 20,94 | 4x | 83,76 |
| v0.1.0 — Sem HD defeituoso | 21,64 | 4x | 86,56 |
| **v0.1.0 — Recomendada** | **28,24** | **2x** | **56,48** |
| v0.2.0 — Adaptive VRAM desativado | 26,61 | 2x | 53,22 |
| v0.2.0 — Adaptive VRAM ativado | 24,87 | 2x | 49,74 |

### Interpretação dos resultados

O FPS do renderer corresponde à métrica registrada
nos logs durante as sessões de gameplay.

O FPS projetado com Frame Generation é calculado
multiplicando o FPS registrado pelo fator de geração
de quadros configurado.

Essa projeção pressupõe que a métrica do renderer
corresponde exclusivamente aos quadros base, hipótese
que ainda necessita de validação independente.

**Os valores projetados não representam medições
diretas do FPS final exibido no monitor.**

O desempenho efetivamente exibido pode variar devido
ao ritmo de apresentação dos quadros, descarte de
quadros, custo da geração e taxa de atualização
do monitor.

### Comparativo visual de FPS registrado

    v0.1 FG4x com HD defeituoso  20,94  #####################
    v0.1 FG4x sem HD defeituoso  21,64  ######################
    v0.1 FG2x                   28,24  ############################
    v0.2 Adaptive desativado    26,61  ###########################
    v0.2 Adaptive ativado       24,87  #########################

### Tempo médio por quadro (Frame Time)

Quanto menor o tempo por quadro, melhor.

| Configuração | Tempo médio por quadro | Amostras |
|---|---:|---:|
| v0.1 FG4x com HD defeituoso | 50,20 ms | 276 |
| v0.1 FG4x sem HD defeituoso | 49,43 ms | 111 |
| v0.1 FG2x | 35,64 ms | 89 |
| v0.2 Adaptive desativado | 39,77 ms | 237 |
| v0.2 Adaptive ativado | 42,56 ms | 129 |

## Gerenciamento adaptativo de VRAM

Recurso experimental disponível exclusivamente
na versão v0.2.0.

O gerenciamento adaptativo busca ajustar a margem
de segurança da memória gráfica de acordo com
a disponibilidade de memória informada ao processo.

Durante os testes, a margem adicional de segurança
aumentou progressivamente de 256 MiB para 1024 MiB.

### Comparativo de desempenho

| Métrica | Desativado | Ativado |
|---|---:|---:|
| FPS médio registrado | 26,61 | 24,87 |
| Tempo médio por quadro | 39,77 ms | 42,56 ms |
| Média dos percentis P95 | 46,71 ms | 49,53 ms |
| Média dos percentis P99 | 57,87 ms | 63,26 ms |

O funcionamento do gerenciamento adaptativo foi
observado nos logs, mas não foi demonstrado ganho
de FPS nas sessões analisadas.

O recurso permanece desativado por padrão.

### Como ativar

Defina a variável de ambiente:

    LARP_ADAPTIVE_VRAM=1

### Como desativar

    LARP_ADAPTIVE_VRAM=0

## Testes automatizados e validação

### Versão v0.1.0

- Compilação em modo release concluída com sucesso.
- Compilação realizada no Linux utilizando LLVM.
- Alvo de compilação Windows x86-64 MSVC.
- 20 testes unitários do BCPack aprovados.
- Nenhum teste reprovado.
- Dois testes ignorados.
- Testes de gameplay realizados em AMD RDNA4.

### Versão v0.2.0

- Compilação em modo release concluída com sucesso.
- Integração das otimizações do PR #185 do LARP.
- Testes com gerenciamento adaptativo de VRAM ativado.
- Testes com gerenciamento adaptativo de VRAM desativado.
- Testes de gameplay realizados em AMD RDNA4.

### Integridade dos arquivos

Os executáveis das duas versões foram verificados
utilizando hashes SHA-256.

A validação completa de regressões gráficas ainda
não foi concluída.

## Metodologia e limitações

Os resultados apresentados são provenientes de
sessões exploratórias de gameplay, não constituindo
benchmarks controlados.

- Foram utilizadas cinco sessões de gameplay.
- As médias são aritméticas, calculadas a partir
  das amostras periódicas dos logs.
- Foram consideradas amostras com mais de
  1.000 chamadas de desenho por quadro.
- Os valores P95 e P99 representam médias dos
  percentis registrados em cada intervalo.
- Esses percentis não correspondem aos percentis
  globais de toda a sessão.
- O FPS final com Frame Generation não foi
  medido independentemente.
- Os percursos, cenas, duração e condições de cache
  não foram idênticos entre as sessões.
- Foram observados picos de Frame Time e utilização
  de memória virtual durante os testes.
- Um HD secundário defeituoso provocou pressão
  significativa de entrada e saída no sistema
  durante os testes iniciais.
- Ainda não foi realizado um benchmark controlado
  contra o LARP v1.1.2 original.
- Não há garantia de ganho de desempenho em
  todas as configurações de hardware.

A compatibilidade com placas NVIDIA, Intel e outras
arquiteturas AMD ainda não foi validada
independentemente por este projeto.

## Configuração recomendada para testes iniciais

| Configuração | Recomendação |
|---|---|
| Versão | LARP Hybrid v0.1.0 |
| Resolução de saída | 2560 × 1440 |
| Upscaling | FSR |
| Escala de renderização | 75% |
| Frame Generation | MVFG 2x |
| Meta de FPS base | 30 FPS |
| Adaptive VRAM | Desativado |

A versão v0.1.0 apresentou o maior FPS médio
registrado entre as sessões analisadas.

A versão v0.2.0 permanece experimental.


## Guias de instalação e suporte

Para facilitar a instalação e configuração do LARP Hybrid,
foram disponibilizados dois guias completos em português:

| Documentação | Conteúdo |
|---|---|
| [Instalação no Linux](INSTALACAO-LINUX.md) | Drivers, Vulkan, UMU Launcher, GE-Proton, dependências, configuração gráfica e primeira execução. |
| [Solução de problemas](SOLUCAO-DE-PROBLEMAS.md) | Stuttering, FPS, RAM, VRAM, Swap, GTT, shaders, pipelines e coleta de logs. |

Os tutoriais utilizam o Linux Mint 22.3 como referência.

Recomenda-se a versão v0.1.0 para os testes iniciais.


## Instalação

As versões disponibilizadas contêm executáveis
de substituição, não instaladores completos.

É necessária uma instalação compatível do LARP
original e uma cópia do jogo obtida legalmente.

1. Encerre completamente o LARP.
2. Faça uma cópia de segurança do arquivo bin/larp.exe.
3. Baixe e extraia a versão desejada do LARP Hybrid.
4. Substitua o arquivo bin/larp.exe pelo novo executável.
5. Inicie utilizando o ambiente de execução existente.

Caso encontre problemas, restaure o executável
original ou a versão anteriormente utilizada.

## Downloads

- [v0.1.0 — Recomendada para testes](https://github.com/ADARKSIDE007/LARP-Hybrid/releases/tag/v0.1.0)
- [v0.2.0 — Experimental](https://github.com/ADARKSIDE007/LARP-Hybrid/releases/tag/v0.2.0)
- [Todas as versões](https://github.com/ADARKSIDE007/LARP-Hybrid/releases)

## Compilação do código-fonte

Consulte os seguintes arquivos:

- [Script de compilação para Linux](build-linux.sh)
- [Documentação técnica da integração](HYBRID.md)
- [Documentação original do LARP](README-UPSTREAM.md)

## Créditos e agradecimentos

O LARP Hybrid é um projeto derivado não oficial
do LARP, incorporando otimizações selecionadas
do Victory X-Mem.

### Projetos originais

- [gamingwithhomie](https://github.com/gamingwithhomie) — Desenvolvedor do projeto original [LARP](https://github.com/gamingwithhomie/larp).
- [lobomfz](https://github.com/lobomfz) — Desenvolvedor do projeto original [Victory X-Mem](https://github.com/lobomfz/VIctory-xmem).

### Contribuições individuais

| Desenvolvedor | Contribuição | Versão |
|---|---|---|
| [lucamzanon](https://github.com/lucamzanon) | Otimização do decodificador BCPack com AVX2/SSE — [PR #363](https://github.com/lobomfz/VIctory-xmem/pull/363) | v0.1.0 e v0.2.0 |
| [kirksw](https://github.com/kirksw) | Otimizações de CPU e submissão de operações à GPU — [PR #185](https://github.com/gamingwithhomie/larp/pull/185) | v0.2.0 |
| [tommiehansen](https://github.com/tommiehansen) | Inspiração para o gerenciamento adaptativo de VRAM — [PR #356](https://github.com/lobomfz/VIctory-xmem/pull/356) | v0.2.0 |
| [ADARKSIDE007](https://github.com/ADARKSIDE007) | Integração, adaptação, compilação, testes e manutenção do LARP Hybrid | v0.1.0 e v0.2.0 |

Agradecimentos especiais a todos os desenvolvedores,
mantenedores, colaboradores e membros da comunidade
envolvidos nos projetos originais.

O LARP Hybrid não reivindica a autoria dos projetos
originais nem das contribuições de seus desenvolvedores.

- [Colaboradores do LARP](https://github.com/gamingwithhomie/larp/graphs/contributors)
- [Colaboradores do Victory X-Mem](https://github.com/lobomfz/VIctory-xmem/graphs/contributors)
- [Créditos detalhados](CREDITS.md)

## Contribuições da comunidade

São bem-vindos:

- Relatos de desempenho.
- Testes em diferentes configurações de hardware.
- Relatos de falhas e problemas gráficos.
- Sugestões de otimização.
- Contribuições ao código-fonte.

Ao relatar problemas, informe o hardware utilizado,
sistema operacional, versão dos drivers, resolução,
configurações gráficas e versão do LARP Hybrid.

[Relatar problemas ou enviar sugestões](https://github.com/ADARKSIDE007/LARP-Hybrid/issues)

## Licença

GNU General Public License v3.0.

Consulte o arquivo [LICENSE](LICENSE) e os avisos
de licenciamento de terceiros.

Os créditos e avisos de direitos autorais originais
são preservados.

Este é um projeto comunitário independente, sem
vínculo oficial com os desenvolvedores do jogo
ou com os projetos originais.

A redistribuição de recursos derivados de terceiros
está condicionada às respectivas permissões e licenças.
