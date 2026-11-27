# Estratégias de exceção

Decisão formal: `docs/adr/0002-estrategia-de-excecoes.md`.

## 1. Status + exceção pendente (padrão sugerido)
- Cada função retorna o valor normalmente e o runtime mantém `jrt_pending` (por thread).
- Após cada chamada que possa lançar: `if (jrt_pending) goto handler_or_return;`.
- `athrow`: `jrt_pending = obj; goto handler_or_return;`.
- Handler: compara tipo (`jrt_instanceof`) na ordem da tabela de exceções; se nenhum casa, retorna ao chamador com `jrt_pending` ainda definido.
- Prós: portável, previsível; contras: código maior.

## 2. setjmp/longjmp
- Custo ~zero sem exceção. Cuidado: locais modificados após `setjmp` precisam de `volatile`; interação com GC e com `finally` é frágil.

## 3. Unwind tables
- Mais rápido no caminho feliz, mas dependente de ABI/plataforma e complexo. Fora de escopo inicial.

## Pontos que lançam implicitamente
`idiv/irem/ldiv/lrem`, `*aload/*astore`, `arraylength`, `getfield/putfield`, `invoke*` com receptor `null`, `checkcast`, `new` (OOM), `anewarray/newarray` (tamanho negativo), `monitorenter` em `null`, `athrow null`.
