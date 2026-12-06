# Guia de instalação do LARP Hybrid no Linux

Tutorial de instalação e configuração do LARP Hybrid,
baseado no ambiente utilizado durante o desenvolvimento.

## 1. Ambiente de referência

| Componente | Configuração testada |
|---|---|
| Processador | AMD Ryzen 7 5700X |
| GPU | Radeon RX 9060 XT 16 GB |
| RAM | 16 GB DDR4 3000 MHz |
| Sistema | Linux Mint 22.3 |
| Driver | Mesa RADV 25.2.8 |
| Proton | GE-Proton 11-16 |
| UMU Launcher | 1.4.4 |
| Swap | 32 GiB |
| Armazenamento | SSD |

Essas especificações não representam requisitos mínimos oficiais.

Outras distribuições e arquiteturas gráficas ainda não foram
validadas independentemente.

## 2. Atualização do sistema

Para Linux Mint e distribuições derivadas do Ubuntu:

```bash
sudo apt update
sudo apt upgrade
```

Reinicie caso sejam instaladas atualizações de kernel.

## 3. Drivers AMD e Vulkan

```bash
sudo dpkg --add-architecture i386
sudo apt update
sudo apt install -y mesa-vulkan-drivers \
    mesa-vulkan-drivers:i386 \
    vulkan-tools mesa-utils \
    libvulkan1 libvulkan1:i386
```

Verifique o reconhecimento da GPU:

```bash
lspci -k | grep -EA3 'VGA|3D|Display'
```

Verifique o Vulkan e o Mesa:

```bash
vulkaninfo --summary
glxinfo -B
```

Teste a renderização:

```bash
vkcube
```

O driver amdgpu deve estar ativo em placas AMD compatíveis.

A versão do Mesa disponível depende da distribuição.
Não instale drivers de fontes desconhecidas.

Usuários NVIDIA devem utilizar os drivers apropriados.
Essa configuração ainda não foi validada pelo Hybrid.

## 4. Dependências

```bash
sudo apt install -y curl wget git unzip zip \
    cabextract winetricks python3
```

## 5. UMU Launcher

O UMU permite executar aplicações Windows com Proton
fora da interface da Steam.

Projeto oficial:

https://github.com/Open-Wine-Components/umu-launcher

Verifique a disponibilidade do pacote:

```bash
apt-cache policy umu-launcher
```

Caso esteja disponível:

```bash
sudo apt install umu-launcher
```

Caso contrário, obtenha um pacote compatível com sua
distribuição nas versões oficiais:

https://github.com/Open-Wine-Components/umu-launcher/releases

Para instalar um pacote DEB baixado, ajuste o caminho:

```bash
sudo apt install ./umu-launcher.deb
```

Verifique:

```bash
command -v umu-run
```

## 6. GE-Proton

Projeto oficial:

https://github.com/GloriousEggroll/proton-ge-custom/releases

A versão utilizada nos testes foi GE-Proton 11-16.

Baixe o arquivo correspondente e verifique sua integridade
conforme as instruções do desenvolvedor.

```bash
mkdir -p "$HOME/.local/share/Steam/compatibilitytools.d"
```

Extraia o arquivo baixado, ajustando seu nome:

```bash
tar -xf "$HOME/Downloads/GE-Proton11-16-x86_64.tar.gz" \
    -C "$HOME/.local/share/Steam/compatibilitytools.d"
```

Confira:

```bash
ls "$HOME/.local/share/Steam/compatibilitytools.d"
```

## 7. Preparação do LARP original

O Hybrid não é um ambiente de execução completo.

Obtenha o pacote completo do LARP v1.1.2 compatível
com Linux e Proton no projeto original:

https://github.com/gamingwithhomie/larp/releases

Crie o diretório:

```bash
mkdir -p "$HOME/LARP-Hybrid-Runtime"
```

Extraia o pacote original nesse diretório.

A estrutura esperada neste tutorial é:

    LARP-Hybrid-Runtime/
        Larp/
            bin/
            linux/
            docs/

Confira:

```bash
ls "$HOME/LARP-Hybrid-Runtime/Larp"
```

Consulte também a documentação Linux do projeto original.

## 8. Instalação do LARP Hybrid

Baixe a versão recomendada e seu arquivo SHA-256:

https://github.com/rafaelprimo14-ctrl/LARP-Hybrid/releases

Verifique a integridade:

```bash
cd "$HOME/Downloads"
sha256sum -c LARP-Hybrid-v0.1.0-Linux.zip.sha256
```

Extraia:

```bash
unzip LARP-Hybrid-v0.1.0-Linux.zip
```

Com o jogo encerrado, faça backup do executável original:

```bash
cd "$HOME/LARP-Hybrid-Runtime/Larp"
cp -n bin/larp.exe bin/larp-original-backup.exe
```

Instale o Hybrid:

```bash
cp "$HOME/Downloads/LARP-Hybrid-v0.1.0-Linux/bin/larp.exe" \
   "$HOME/LARP-Hybrid-Runtime/Larp/bin/larp.exe"
```

Preserve as DLLs e demais componentes originais.

## 9. Arquivos do jogo

É necessária uma cópia do jogo obtida legalmente,
compatível com o ambiente original do LARP.

O Hybrid não fornece os arquivos do jogo.

O jogo pode estar armazenado em outro SSD, inclusive
em uma partição Windows acessível pelo Linux.

Não é necessário duplicar os arquivos se a partição
estiver corretamente montada.

Evite gravar em partições Windows hibernadas.

## 10. Configuração do ambiente

Crie um diretório para os dados:

```bash
mkdir -p "$HOME/LARP-Hybrid-Data"
```

Crie o arquivo de configuração:

```bash
nano "$HOME/LARP-Hybrid-Runtime/linux.env"
```

Insira o conteúdo abaixo, ajustando os caminhos
conforme sua instalação:

```bash
LARP_HOME="$HOME/LARP-Hybrid-Data"
PROTONPATH="$HOME/.local/share/Steam/compatibilitytools.d/GE-Proton11-16-x86_64"
LARP_LINUX_GPU="amd"
LARP_FRAME_RATE="30"
LARP_UPSCALER="fsr"
LARP_UPSCALER_SCALE="0.75"
LARP_DISPLAY_MODE="borderless"
LARP_FRAME_GENERATION="2"
LARP_FRAME_GENERATOR="mvfg"
LARP_RESOLUTION="2560x1440"
LARP_FSR_PATH="Z:\\home\\$(whoami)\\LARP-Hybrid-Runtime\\Larp\\bin\\fsr"
export LARP_ADAPTIVE_VRAM="0"
```

Salve com Ctrl+O, Enter e Ctrl+X.

Confira se os caminhos do Proton e FSR correspondem
aos diretórios existentes.

## 11. Configuração gráfica recomendada

| Configuração | Valor |
|---|---|
| Resolução de saída | 2560 x 1440 |
| Resolução interna aproximada | 1920 x 1080 |
| Upscaling | AMD FSR 4.1.2 |
| Escala de renderização | 75% |
| Frame Generation | MVFG 2x |
| Meta de FPS base | 30 FPS |
| Modo de exibição | Janela sem bordas |
| Adaptive VRAM | Desativado |

Essas configurações são referências para o hardware testado.

GPUs com menor desempenho podem exigir ajustes.

## 12. Preparação do ambiente Proton

```bash
cd "$HOME/LARP-Hybrid-Runtime/Larp"
bash linux/run.sh --help
```

Prepare o ambiente:

```bash
LARP_LINUX_CONFIG="$HOME/LARP-Hybrid-Runtime/linux.env" \
bash linux/run.sh --setup
```

Aguarde a instalação das dependências e a preparação
do prefixo Proton.

## 13. Primeira execução

Substitua o caminho de exemplo pelo caminho real
do executável compatível do jogo:

```bash
cd "$HOME/LARP-Hybrid-Runtime/Larp"

LARP_LINUX_CONFIG="$HOME/LARP-Hybrid-Runtime/linux.env" \
bash linux/run.sh "/caminho/para/executavel-do-jogo.exe"
```

A primeira execução pode envolver:

- Preparação do prefixo Proton.
- Carregamento de shaders.
- Preparação de pipelines gráficos.
- Criação de caches.
- Maior utilização de CPU, RAM e armazenamento.

Aguarde os processos iniciais.

Não apague os caches sem necessidade.

## 14. Memória Swap

Durante os testes foram utilizados 32 GiB de Swap.

Verifique sua configuração:

```bash
free -h
swapon --show
df -h /
```

Swap pode ajudar a evitar encerramentos por falta
de memória, mas não substitui RAM física.

A utilização intensa de Swap pode causar stuttering.

Caso seja necessário aumentar a Swap, consulte
a documentação da distribuição e do sistema de arquivos.

Não é obrigatório utilizar 32 GiB.

## 15. Memória GTT

O ambiente testado utilizava aproximadamente 11 GiB de GTT.

A GTT utiliza memória do sistema acessível pela GPU
e não equivale à VRAM física.

Alterações nos parâmetros do kernel e GRUB não são
obrigatórias e não devem ser aplicadas indiscriminadamente.

## 16. Gerenciamento adaptativo de VRAM

Disponível somente na versão v0.2.0.

Para ativar, altere o arquivo linux.env:

```bash
export LARP_ADAPTIVE_VRAM="1"
```

Para desativar:

```bash
export LARP_ADAPTIVE_VRAM="0"
```

Reinicie o jogo após a alteração.

O recurso permanece experimental e desativado por padrão.

## 17. Atalho na área de trabalho

Crie um script de inicialização:

```bash
nano "$HOME/LARP-Hybrid-Runtime/iniciar-jogo.sh"
```

Insira o conteúdo abaixo, ajustando o caminho do jogo:

```bash
#!/usr/bin/env bash
set -e
cd "$HOME/LARP-Hybrid-Runtime/Larp"
export LARP_LINUX_CONFIG="$HOME/LARP-Hybrid-Runtime/linux.env"
exec bash linux/run.sh "/caminho/para/executavel-do-jogo.exe"
```

Conceda permissão de execução:

```bash
chmod +x "$HOME/LARP-Hybrid-Runtime/iniciar-jogo.sh"
```

Crie um lançador pelo menu de contexto da área
de trabalho, utilizando o script como comando.

## 18. Restauração do executável original

Encerre o jogo antes de executar:

```bash
cd "$HOME/LARP-Hybrid-Runtime/Larp"
cp bin/larp-original-backup.exe bin/larp.exe
```

## 19. Documentação adicional

- [Página principal](README.md)
- [Solução de problemas](SOLUCAO-DE-PROBLEMAS.md)
- [Documentação técnica](HYBRID.md)
- [Documentação original](README-UPSTREAM.md)

Este tutorial foi elaborado com base no ambiente testado.

Os procedimentos podem exigir adaptações conforme
a distribuição, o hardware e os caminhos de instalação.

O tutorial completo ainda não foi validado em uma
instalação Linux limpa.
