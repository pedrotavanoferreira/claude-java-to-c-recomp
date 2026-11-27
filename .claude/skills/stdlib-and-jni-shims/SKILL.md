---
name: stdlib-and-jni-shims
description: Plan and write C shims for JDK APIs, handle JNI/native methods, invokedynamic/lambdas and reflection policy. Use when a program calls java.* APIs, lambdas, string concatenation indy or native methods.
---
# stdlib-and-jni-shims

## Quando usar
O recompilador encontrou uma chamada ao JDK sem implementação, um `invokedynamic`, um método `native` ou uso de reflection.

## Fluxo
1. Descobrir lacunas: `python scripts/find_unsupported_apis.py app.jar` (compara com `references/supported-apis.txt`).
2. Priorizar pelo que o programa usa: `references/jdk-surface-priority.md`.
3. Escrever o shim seguindo `references/shim-guidelines.md`; registre a API em `references/supported-apis.txt`.
4. `invokedynamic`/lambdas/concatenação: `references/invokedynamic-and-lambdas.md`.
5. Reflection e class loading: `references/reflection-policy.md` (falhar com erro claro).
6. Cubra o shim com teste diferencial (`skills/differential-testing`).

## Regras
- Um shim reproduz a semântica observável (incluindo exceções) do JDK, não a implementação interna.
- API não suportada ⇒ erro explícito do recompilador, nunca comportamento silenciosamente diferente.
