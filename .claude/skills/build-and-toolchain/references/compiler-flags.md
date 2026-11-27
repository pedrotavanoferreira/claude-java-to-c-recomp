# Flags

| Flag | Por quê |
|---|---|
| `-std=c17` | padrão alvo |
| `-fwrapv` | overflow sinalizado com wraparound, como o Java |
| `-fno-strict-aliasing` | acessos via `jrt_obj*`/casts de layout |
| `-ffp-contract=off` | evita FMA implícito que altera resultados de ponto flutuante |
| `-fno-fast-math` (padrão) | nunca habilitar `-ffast-math` |
| `-Wall -Wextra -Wpedantic` | qualidade |
| `-O2` (release) / `-O0 -g` (debug) | |
| `-fsanitize=address,undefined` | debug/CI (ver `skills/runtime-memory-gc`) |

Em x86_64, o padrão já usa SSE2 para `float/double` (sem precisão estendida do x87). Em 32-bit x86, use `-msse2 -mfpmath=sse`.
Confirme comportamento em gcc e clang; flags diferem em detalhes (`-ffp-contract` tem valores distintos). TODO(owner): validar na versão exata de cada compilador.
