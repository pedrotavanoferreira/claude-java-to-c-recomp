# Tecnologia

TODO(owner): confirmar todas as premissas abaixo.

| Item | Premissa |
|---|---|
| Java de entrada | 21 (class file major 65) |
| Linguagem de saída | C17 |
| Compiladores | gcc ≥ 12 e clang ≥ 15 |
| Plataforma alvo | Linux x86_64 (primeiro); cross-compile depois |
| Tooling do recompilador | Python 3.11+ (parsing de class file próprio ou via `javap`) |
| GC (fase inicial) | arena/sem coleta; ver `skills/runtime-memory-gc` |
| Exceções | retorno de status + variável de exceção pendente; ver `skills/control-flow-and-exceptions` |

## Flags de compilação do C gerado
`-std=c17 -O2 -Wall -Wextra -Wpedantic -fno-strict-aliasing -fwrapv`
Em modo debug: `-O0 -g -fsanitize=address,undefined -fno-omit-frame-pointer`.
Justificativas em `skills/build-and-toolchain/references/compiler-flags.md`.
