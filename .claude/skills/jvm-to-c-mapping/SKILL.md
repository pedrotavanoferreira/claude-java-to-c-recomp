---
name: jvm-to-c-mapping
description: Decide how JVM types, objects, fields, method dispatch, symbol names and numeric semantics map to C. Use when writing lowering/emission code or the runtime object model.
---
# jvm-to-c-mapping

## Quando usar
Ao implementar ou revisar: tipos C para primitivos/arrays/referências, layout de objetos, vtables, mangling de nomes, aritmética (overflow, divisão, shifts, float).

## Fluxo
1. Tipos e conversões: `references/type-mapping.md`.
2. Layout de objeto e herança: `references/object-layout.md`.
3. Cada `invoke*`: `references/method-dispatch.md`.
4. Nomes de símbolos: `references/name-mangling.md`; gere/valide com `python scripts/mangle.py`.
5. Semântica numérica: `references/integer-semantics.md` (e `steering/semantics-contract.md`).
6. Prototipar vtables: `python scripts/gen_vtable_example.py hierarchy.json`.
7. Toda divergência de semântica precisa de ADR.

## Regras
- Use tipos de largura fixa; nunca `int`/`long` nus.
- Divisão, shifts e conversões float→int usam helpers do runtime (`jrt_idiv`, `jrt_ishl`, `jrt_d2i`...), não operadores C crus.
- Mangling é determinístico e sem colisões; valide com `mangle.py --check`.
