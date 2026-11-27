# Prioridade da superfície do JDK

Ordem sugerida (confirme com `find_unsupported_apis.py` no seu .jar):
1. `java.lang`: `Object`, `String`, `StringBuilder`, `Math`, `Integer/Long/Double/Boolean/Character` (wrappers e estáticos), `System.out/err`, `System.arraycopy`, `Throwable` e exceções comuns.
2. `java.util`: `ArrayList`, `HashMap`, `HashSet`, `Arrays`, `Objects`, `Iterator`, `Optional`.
3. `java.io`: `PrintStream`, `BufferedReader` sobre stdin, arquivos simples.
4. `java.util.function` e `java.util.stream`: só após suporte a lambdas (fase 5); streams são grandes, avalie caso a caso.
5. `java.time`, `java.nio`, concorrência (`java.util.concurrent`): últimas.

## Estratégia
Prefira **portar o código Java do OpenJDK** (já bytecode, recompilado como qualquer outra classe) para classes que dependem só de outras classes puras (ex.: `ArrayList`, `HashMap`); reserve shims em C para o que toca o SO ou a JVM (I/O, `System`, `Thread`, `Class`, `Unsafe`). Verifique licenciamento (GPLv2 + Classpath Exception) antes de redistribuir. TODO(owner).
