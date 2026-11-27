---
name: differential-testing
description: Compare program behavior between the JVM and the recompiled C binary (stdout, exit code), handle nondeterminism, fuzz and minimize failing cases. Use after any change to the emitter or runtime, and when a test diverges.
---
# differential-testing

## Quando usar
Validar qualquer mudança de semântica, adicionar teste de regressão, investigar divergência JVM × C.

## Fluxo
1. Escreva um programa pequeno e determinístico em `tests/programs/<nome>/Main.java` (um comportamento por programa).
2. Compile (`javac`), recompile para C e gere o binário (`skills/build-and-toolchain`).
3. Compare: `bash scripts/run_diff.sh Main tests/programs/<nome>/classes ./out/main`.
4. Se divergir, reduza: `python scripts/minimize_failure.py --input entrada.txt --cmd './meu_teste.sh {}'`.
5. Siga a triagem em `skills/debugging-recomp`.
6. Metodologia: `references/methodology.md`; fontes de não determinismo: `references/nondeterminism.md`; fuzz: `references/fuzzing-guide.md`.

## Regras
- Todo bug corrigido vira teste permanente.
- Divergência aceita ⇒ registrar em `tests/known-divergences.md` com justificativa e ADR.
