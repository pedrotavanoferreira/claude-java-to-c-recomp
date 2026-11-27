# Arquitetura

```
.jar/.class → loader → IR (CFG + SSA) → lowering → emissão C → compilador C ─┐
                                                                runtime C ───┴→ binário
```

1. **Loader**: lê class files (constant pool, campos, métodos, atributos `Code`, `StackMapTable`, `Exceptions`). Ver `skills/bytecode-analysis`.
2. **IR**: divide métodos em blocos básicos, constrói CFG e converte a pilha em valores nomeados (SSA). Ver `skills/control-flow-and-exceptions`.
3. **Lowering**: mapeia tipos, chamadas e acesso a campos para construções C. Ver `skills/jvm-to-c-mapping`.
4. **Emissão**: gera `.c`/`.h` com nomes mangled determinísticos.
5. **Runtime**: objetos, arrays, strings, exceções, GC, monitores e shims do JDK. Ver `skills/runtime-memory-gc` e `skills/stdlib-and-jni-shims`.

## Decisões em aberto
Ver `docs/adr/`. Pendentes: estratégia de exceções (ADR-0002) e GC inicial (ADR-0003).

## Princípios
- Falhar alto: construção não suportada ⇒ erro claro do recompilador.
- Determinismo: mesma entrada ⇒ mesma saída C byte a byte.
- Camadas finas: o runtime só contém o que o código gerado não consegue expressar sozinho.
