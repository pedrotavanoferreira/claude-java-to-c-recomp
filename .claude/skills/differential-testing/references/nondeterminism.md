# Fontes de não determinismo

| Fonte | Como lidar |
|---|---|
| `Object.hashCode()` / `System.identityHashCode` | não imprimir; ou normalizar no teste |
| Ordem de iteração de `HashMap`/`HashSet` | implementar como no OpenJDK ou ordenar antes de imprimir |
| `System.nanoTime`, `currentTimeMillis` | não imprimir; só medir intervalos |
| `Random` sem semente | usar semente fixa (o algoritmo LCG do `java.util.Random` é especificado) |
| Threads | evitar nas fases 1–4; depois usar sincronização determinística |
| Endereços em `toString()` padrão (`Classe@hash`) | evitar em testes |
| Variáveis de ambiente, locale, timezone | fixar (`LC_ALL=C`, `TZ=UTC`) |
| Stack traces | comparar só a primeira linha ou o tipo da exceção |
