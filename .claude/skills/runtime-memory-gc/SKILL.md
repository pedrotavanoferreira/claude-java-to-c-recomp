---
name: runtime-memory-gc
description: Design and debug the C runtime memory model - allocation, GC strategy, strings and arrays, threads and monitors, memory model. Use when touching runtime/ or investigating leaks, crashes or races.
---
# runtime-memory-gc

## Quando usar
Implementar alocação de objetos/arrays, escolher ou trocar o GC, tratar `String`/arrays, `synchronized`/threads, ou investigar vazamento, corrupção de memória e data races.

## Fluxo
1. Estratégia de GC e critérios de troca: `references/gc-options.md` (decisão formal: ADR-0003).
2. Strings e arrays no runtime: `references/string-and-array-runtime.md`.
3. Threads e monitores: `references/threads-and-monitors.md`.
4. Modelo de memória (volatile, ordenação): `references/memory-model.md`.
5. Validar mudanças: `bash scripts/run_with_sanitizers.sh runtime/*.c tests/c/main.c`.
6. Vazamentos: `bash scripts/leak_report.sh ./binario [args]`.

## Regras
- Toda alocação passa por `jrt_alloc*` (um único ponto para trocar o GC).
- Checagem de bounds e `null` é do código gerado/helper, nunca implícita.
- Sanitizers (ASan/UBSan, e TSan para threads) fazem parte do quality gate.
