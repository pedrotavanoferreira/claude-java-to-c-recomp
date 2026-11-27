# Fuzz

## Entradas
- **Gerador de expressões aritméticas**: produz programas Java pequenos com operadores sobre `int/long/float/double` e valores de borda; imprime resultados. Ótimo para a fase 1.
- **Mutação de bytecode** (avançado): alterar constantes/operandos de classes válidas mantendo o verificador feliz.

## Procedimento
1. Gerar N programas com semente registrada.
2. Rodar JVM e C com `run_diff.sh`.
3. Ao divergir, salvar semente + programa e minimizar (`minimize_failure.py`).
4. Promover o caso mínimo a teste de regressão em `tests/programs/`.

## Dicas
- Limite profundidade/tamanho para manter tempo de execução baixo.
- Evite construções que dependam de não determinismo (ver `nondeterminism.md`).
