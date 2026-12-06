# Solução de problemas — LARP Hybrid

Guia de diagnóstico e solução de problemas durante
a execução do LARP Hybrid no Linux.

## 1. O jogo não inicia

Verifique:

- Instalação do UMU Launcher.
- Instalação do GE-Proton.
- Caminho do executável do jogo.
- Compatibilidade do ambiente LARP original.
- Presença das dependências necessárias.
- Permissões de acesso aos arquivos.

Execute:

```bash
command -v umu-run
command -v winetricks
vulkaninfo --summary
```

Confira as configurações do ambiente:

```bash
cd "$HOME/LARP-Hybrid-Runtime/Larp"

LARP_LINUX_CONFIG="$HOME/LARP-Hybrid-Runtime/linux.env" \
bash linux/run.sh --print-env
```

## 2. Tela preta ou problemas gráficos

Verifique os drivers gráficos:

```bash
glxinfo -B
vulkaninfo --summary
```

Possíveis causas:

- Driver gráfico incompatível ou desatualizado.
- Componentes ausentes do LARP original.
- Problemas na tradução de shaders.
- Incompatibilidade de caches.
- Problemas específicos da arquitetura gráfica.

Consulte a documentação original antes de substituir
DLLs ou outros componentes gráficos.

## 3. Travamentos e stuttering

Recomendações iniciais:

- Utilize inicialmente a versão v0.1.0.
- Experimente MVFG 2x em vez de 4x.
- Mantenha a meta inicial de 30 FPS base.
- Encerre aplicativos desnecessários.
- Utilize SSD.
- Verifique a utilização de RAM e VRAM.
- Aguarde a preparação dos pipelines gráficos.
- Evite apagar os caches repetidamente.

Nos testes realizados, MVFG 2x apresentou maior FPS
médio registrado do que MVFG 4x.

Esse resultado não constitui uma regra universal,
pois as sessões não foram controladas.

## 4. Verificação de RAM e Swap

```bash
free -h
swapon --show
```

Monitoramento contínuo:

```bash
watch -n 2 free -h
```

Verificação de paginação:

```bash
vmstat 1
```

Principais indicadores:

- si: leitura de dados da Swap.
- so: gravação de dados na Swap.
- wa: espera por operações de entrada e saída.

Swap ocupada não significa necessariamente que
existe paginação intensa naquele momento.

Swap não substitui memória RAM física.

## 5. Verificação da memória gráfica AMD

```bash
for d in /sys/class/drm/card*/device; do
    if [ -r "$d/mem_info_vram_used" ]; then
        echo "$d"
        echo "VRAM utilizada:"
        cat "$d/mem_info_vram_used"
        echo "GTT utilizada:"
        cat "$d/mem_info_gtt_used"
    fi
done
```

Os valores são apresentados em bytes.

Para converter em MiB, divida por 1048576.

A GTT utiliza memória do sistema e não equivale
à memória VRAM física da placa de vídeo.

## 6. Pressão sobre memória e armazenamento

```bash
cat /proc/pressure/memory
cat /proc/pressure/io
```

Valores elevados podem indicar que tarefas estão
aguardando recursos de memória ou armazenamento.

Analise esses indicadores em conjunto com os
logs de gameplay.

## 7. Problemas de armazenamento

Durante os testes, um HD secundário defeituoso
provocou pressão significativa de entrada e saída,
inclusive com o jogo encerrado.

Verifique os dispositivos:

```bash
lsblk -o NAME,MODEL,SIZE,TRAN,MOUNTPOINTS
```

Verifique possíveis erros:

```bash
sudo dmesg -T | grep -Ei \
'I/O error|hard resetting|failed command|ata[0-9]'
```

Caso existam erros recorrentes:

- Faça backup dos dados importantes.
- Verifique cabos e conexões.
- Avalie a saúde do dispositivo.
- Considere substituir o armazenamento defeituoso.

Não desconecte dispositivos SATA internos com
o computador ligado.

## 8. FPS abaixo do esperado

Configuração inicial de referência para RDNA4:

```bash
LARP_FRAME_RATE="30"
LARP_UPSCALER="fsr"
LARP_UPSCALER_SCALE="0.75"
LARP_FRAME_GENERATION="2"
LARP_FRAME_GENERATOR="mvfg"
LARP_RESOLUTION="2560x1440"
```

Essas variáveis devem ser ajustadas no arquivo
linux.env utilizado pelo ambiente de execução.

Caso necessário, experimente:

- Reduzir a resolução de saída.
- Reduzir a escala de renderização.
- Desativar temporariamente o Frame Generation.
- Testar a versão v0.1.0.

Altere uma configuração por vez para facilitar
a identificação da origem do problema.

## 9. Frame Generation e FPS

O FPS registrado pelo renderer não deve ser
automaticamente confundido com o FPS final
exibido no monitor.

A multiplicação do FPS registrado pelo fator
de Frame Generation constitui apenas uma projeção,
condicionada à natureza da métrica registrada.

Utilize ferramentas de monitoramento adequadas
e verifique se contabilizam os quadros gerados.

## 10. Gerenciamento adaptativo de VRAM

Caso encontre problemas na versão v0.2.0,
desative o recurso no arquivo linux.env:

```bash
export LARP_ADAPTIVE_VRAM="0"
```

Reinicie o jogo após a alteração.

Caso o problema persista, experimente a v0.1.0.

O gerenciamento adaptativo permanece experimental.

## 11. Shaders e pipelines gráficos

A primeira execução pode apresentar maior tempo
de carregamento devido à preparação de shaders,
pipelines e caches.

Recomendações:

- Aguarde a conclusão dos processos iniciais.
- Preserve os caches compatíveis.
- Evite apagar caches sem necessidade.
- Consulte a documentação original antes de
  migrar caches entre versões diferentes.

A conclusão da preparação inicial não garante
a ausência de stuttering durante o gameplay.

## 12. Coleta de logs

Caso tenha utilizado os caminhos sugeridos
no tutorial de instalação:

```bash
cp "$HOME/LARP-Hybrid-Data/play.log" \
   "$HOME/Downloads/larp-gameplay.txt"
```

Antes de compartilhar logs publicamente, remova
nomes de usuário, caminhos pessoais e outras
informações que possam identificar seus arquivos.

Não compartilhe senhas, tokens, chaves ou arquivos
proprietários do jogo.

## 13. Monitoramento completo durante o gameplay

Execute em outro terminal enquanto joga:

```bash
while true; do
    echo "===== $(date +%T) ====="
    free -m

    for d in /sys/class/drm/card*/device; do
        if [ -r "$d/mem_info_vram_used" ]; then
            for m in mem_info_vram_used mem_info_gtt_used; do
                if [ -r "$d/$m" ]; then
                    echo "$m: $(($(cat "$d/$m") / 1048576)) MiB"
                fi
            done

            if [ -r "$d/gpu_busy_percent" ]; then
                echo "GPU: $(cat "$d/gpu_busy_percent")%"
            fi
        fi
    done

    vmstat 1 2 | tail -1
    cat /proc/pressure/io
    cat /proc/pressure/memory

    sleep 3
done | tee "$HOME/Downloads/larp-monitor.txt"
```

Pressione Ctrl+C para encerrar o monitoramento.

O arquivo larp-monitor.txt será salvo na pasta Downloads.

Esse monitoramento permite avaliar:

- Utilização de RAM.
- Utilização de Swap.
- Utilização de VRAM.
- Utilização de GTT.
- Utilização da GPU.
- Atividade de paginação.
- Pressão sobre memória e armazenamento.

## 14. Informações para relatar problemas

Ao abrir uma solicitação de suporte, informe:

- Versão do LARP Hybrid.
- Processador.
- Placa de vídeo.
- Quantidade de VRAM.
- Quantidade de RAM.
- Distribuição Linux.
- Versão do kernel.
- Versão do Mesa ou driver NVIDIA.
- Versão do Proton.
- Resolução de saída.
- Escala de renderização.
- Multiplicador de Frame Generation.
- Situação do Adaptive VRAM.
- Descrição do problema.
- Logs relevantes, sem informações pessoais.

Para verificar a versão do kernel:

```bash
uname -r
```

Relate problemas no repositório:

https://github.com/rafaelprimo14-ctrl/LARP-Hybrid/issues

## 15. Limitações conhecidas

O LARP Hybrid é um projeto experimental.

Não foram realizados testes completos em todas
as arquiteturas gráficas ou distribuições Linux.

Não há garantia de ausência de travamentos,
regressões ou problemas gráficos.

A versão v0.1.0 permanece recomendada para
os testes iniciais da comunidade.

## Documentação adicional

- [Página principal](README.md)
- [Guia de instalação no Linux](INSTALACAO-LINUX.md)
- [Documentação técnica](HYBRID.md)
- [Documentação original](README-UPSTREAM.md)
