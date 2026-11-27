# Contrato de semântica

Define onde a semântica Java **deve** ser preservada e onde **pode** divergir. Qualquer mudança exige ADR.

## Deve preservar
- Aritmética inteira: overflow com wraparound, `idiv`/`irem` com `ArithmeticException` em divisão por zero, `INT_MIN / -1 = INT_MIN`, máscara de shifts (5 bits int, 6 bits long).
- Conversões `d2i`/`f2i`/`d2l`/`f2l` saturantes; NaN → 0.
- Comparações de ponto flutuante com NaN (`fcmpl`/`fcmpg`).
- Ordem de avaliação, inicialização estática e exceções lançadas (tipo e momento).
- `NullPointerException`, `ArrayIndexOutOfBoundsException`, `ClassCastException`, `NegativeArraySizeException` nos pontos previstos.

## Pode divergir (documentar)
- `hashCode()` de objetos sem override e `identityHashCode`.
- Ordem de iteração em `HashMap`/`HashSet` (preferir implementar igual à OpenJDK).
- Tempo de execução, escalonamento de threads, finalizers.
- Mensagens de exceção e conteúdo de stack traces. TODO(owner): definir nível de fidelidade.

## Fora de escopo (falha explícita)
Reflection dinâmica, class loading em runtime, JNI arbitrário: o recompilador deve **falhar com erro claro**, nunca gerar código incorreto em silêncio.
