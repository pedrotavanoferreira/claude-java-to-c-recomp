# Threads e monitores

- Fora de escopo até a fase 5. Antes disso, rodar single-thread e falhar claramente em `Thread.start`.
- Monitor por objeto: reentrante, com contagem e dono (`pthread_mutex_t` recursivo + `pthread_cond_t` para `wait/notify`).
- `monitorenter/monitorexit` devem estar balanceados mesmo com exceções (javac emite handler `any` com `monitorexit`).
- Para evitar custo de um mutex por objeto, aloque o monitor sob demanda (inflação) e guarde um ponteiro no cabeçalho.
- Valide com ThreadSanitizer (`-fsanitize=thread`).
