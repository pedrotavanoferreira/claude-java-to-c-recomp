# Dispatch de métodos

| Instrução | Semântica | Emissão em C |
|---|---|---|
| `invokestatic` | alvo conhecido; dispara `<clinit>` se necessário | chamada direta (+ guarda de inicialização) |
| `invokespecial` | `<init>`, `super.m()`, métodos privados | chamada direta |
| `invokevirtual` | escolha pela classe dinâmica | `obj->cls->vtable[slot](obj, ...)`; **devirtualize** quando o método é `final`/classe `final`/privado |
| `invokeinterface` | busca por interface | itable ou lookup (ver `object-layout.md`) |
| `invokedynamic` | bootstrap resolve o call site | tratado caso a caso; ver `skills/stdlib-and-jni-shims/references/invokedynamic-and-lambdas.md` |

## Detalhes
- Receptor `null` ⇒ `NullPointerException` antes da chamada.
- Assinatura C: primeiro parâmetro `self` (exceto estáticos), depois os argumentos; `long/double` ocupam um parâmetro C (não duas "palavras" como no bytecode).
- Sobrecarga e métodos bridge/sintéticos: emita todos, o mangling inclui o descritor.
- Retorno de exceção: ver `skills/control-flow-and-exceptions` (a convenção escolhida muda a assinatura).
