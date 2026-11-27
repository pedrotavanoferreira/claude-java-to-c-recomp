# Convenções

## Símbolos gerados
- Prefixo `jc_` para tudo que o recompilador emite; `jrt_` para o runtime.
- Mangling determinístico (estilo JNI com sobrecarga), descrito em `skills/jvm-to-c-mapping/references/name-mangling.md` e implementado em `scripts/mangle.py`.

## Estilo de C (runtime)
- C17, sem extensões GNU em headers públicos.
- Tipos de largura fixa (`int32_t`, `int64_t`). Sem `int`/`long` ambíguos.
- Aritmética sinalizada que pode estourar usa helpers (`jrt_iadd` etc.) ou `-fwrapv` documentado.
- Todo `malloc` do runtime passa por `jrt_alloc*`.

## Python (tooling)
- Tipagem com type hints; `ruff` e `black` (TODO(owner): confirmar).
- Scripts auxiliares: `argparse`, `--help`, saída determinística.

## Commits
Mensagens no imperativo, escopo no prefixo: `loader: ...`, `runtime: ...`, `emit: ...`.
