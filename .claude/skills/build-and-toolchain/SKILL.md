---
name: build-and-toolchain
description: Compile the generated C and runtime with correct flags, check the toolchain, cross-compile and keep builds reproducible. Use when setting up or debugging builds, or choosing compiler flags.
---
# build-and-toolchain

## Quando usar
Compilar o C gerado, configurar flags, verificar ferramentas, cross-compilar ou investigar builds não determinísticos.

## Fluxo
1. Verifique o ambiente: `bash scripts/check_toolchain.sh`.
2. Compile: `bash scripts/build_generated.sh out/ [-o binario]` (compila `out/*.c` + `runtime/*.c`).
3. Flags e justificativas: `references/compiler-flags.md`.
4. Cross-compile: `references/cross-compile.md`.
5. Builds reprodutíveis: `references/reproducible-builds.md`.

## Regras
- O C gerado deve compilar sem warnings com `-Wall -Wextra -Wpedantic` em gcc **e** clang.
- Nunca use `-ffast-math`.
