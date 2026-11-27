# Diretrizes para shims

1. Nome C pelo esquema de mangling (`jvm-to-c-mapping/references/name-mangling.md`), implementado em `runtime/shims/<pacote>/<Classe>.c`.
2. Reproduza exceções e valores de borda (ex.: `String.charAt(-1)` ⇒ `StringIndexOutOfBoundsException`).
3. Sem estado global oculto; use o contexto de thread do runtime.
4. Documente o que **não** é suportado no topo do arquivo e levante erro explícito para variantes não implementadas.
5. Adicione a API a `supported-apis.txt` (uma por linha, formato `pkg/Classe.metodo` ou `pkg/Classe` para a classe inteira).
6. Teste diferencial obrigatório para cada API nova.

## Métodos `native` do próprio programa (JNI)
Sem JVM não há `JNIEnv` real. Opções: (a) fornecer uma implementação em C com a assinatura recompilada; (b) expor um `JNIEnv` mínimo (apenas funções usadas). Registrar a decisão em ADR.
