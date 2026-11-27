# Metodologia

## Oráculo
A JVM (`java`) é a referência. Para cada programa compara-se:
1. `stdout` (byte a byte),
2. `stderr` (normalizando stack traces conforme `semantics-contract.md`),
3. código de saída.

## Boas práticas
- Programas pequenos, uma ideia cada, saída determinística.
- Cobrir bordas numéricas (`INT_MIN`, NaN, ±0.0, shifts grandes) e exceções esperadas.
- Rodar a suite com e sem sanitizers.
- Fixar `LC_ALL=C` e `TZ=UTC` em ambos os lados.
- Timeout por teste (ex.: 10 s) para pegar loops infinitos.

## Estrutura
`tests/programs/<nome>/Main.java`, `expected/` opcional (saída congelada quando a JVM não estiver disponível no CI).
