# ADR-0003: GC inicial

- Status: proposto
- Data: TODO(owner)

## Contexto
Programas Java assumem coleta automática de memória.

## Opções consideradas
1. **Arena sem coleta**: trivial, ótimo para programas curtos; vaza em programas longos.
2. **Boehm GC (conservador)**: pouco esforço, dependência externa.
3. **Mark-sweep próprio com shadow stack**: preciso, muito trabalho.

## Decisão
Proposta inicial: opção 1 nas fases 1–3; reavaliar na fase 4. TODO(owner): confirmar.

## Consequências
Ver `skills/runtime-memory-gc/references/gc-options.md`.
