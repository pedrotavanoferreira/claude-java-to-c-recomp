# Modelo de memória

Referência: JLS §17 (Java Memory Model) e JVMS §2.
- Campos `volatile` ⇒ acessos atômicos com ordenação sequencial (`_Atomic` com `memory_order_seq_cst`).
- `synchronized` estabelece happens-before (acquire/release).
- Campos `final` têm garantias de publicação segura após o construtor.
- Acessos não sincronizados a `long`/`double` não-volátil podem não ser atômicos na JVM; em C 64-bit costumam ser, mas isso é detalhe de plataforma.
- Single-thread (fases 1–4): sem requisitos adicionais.
