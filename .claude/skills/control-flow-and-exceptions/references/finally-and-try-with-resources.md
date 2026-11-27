# finally e try-with-resources

## finally
O javac **duplica** o bloco `finally` em cada saída normal (fall-through, `return`, `break`) e adiciona um handler catch-any que executa a cópia e relança (`athrow`). Portanto o recompilador não precisa de suporte especial: basta tratar a tabela de exceções com `type = any` (índice 0) como "captura tudo".

## try-with-resources
Expande para try/catch com `Throwable.addSuppressed` e chamadas `close()`. Requer `Throwable.addSuppressed` no runtime/shims (ver `skills/stdlib-and-jni-shims`).

## Pegadinhas
- Handlers `any` cobrem inclusive o próprio código do handler em alguns padrões de javac (regiões sobrepostas): respeite a ordem da tabela.
- `monitorexit` aparece em handlers de `synchronized` para garantir liberação.
