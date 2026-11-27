---
name: debugging-recomp
description: Triage divergences between JVM and recompiled C output - decide whether the cause is the emitter, runtime, semantics or undefined behavior, compare traces and bisect by class. Use when a differential test fails or the C binary crashes.
---
# debugging-recomp

## Quando usar
Teste diferencial falhou, binário C travou/crashou, saída diferente da JVM.

## Fluxo
1. Classifique a causa com `references/triage-playbook.md` (emissão × runtime × semântica × UB).
2. Reduza o caso (`skills/differential-testing/scripts/minimize_failure.py`).
3. Compare execuções passo a passo: `python scripts/compare_traces.py jvm.trace c.trace`.
4. Localize a classe culpada: `bash scripts/bisect_class.sh classes.txt` (ver cabeçalho do script para variáveis).
5. Consulte `references/common-pitfalls.md` antes de investigar a fundo.
6. Corrija a causa raiz, adicione teste de regressão e, se for semântica, ADR.

## Regras
- Reproduza antes de corrigir; não "conserte" editando o C gerado.
- Rode ASan/UBSan: muitos "bugs de semântica" são UB.
