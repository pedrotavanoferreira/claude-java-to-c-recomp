# Strings e arrays

## Arrays
Cabeçalho (`jrt_obj`) + `int32_t length` + dados. Acessos usam helper com checagem: índice fora de `[0, length)` ⇒ `ArrayIndexOutOfBoundsException`; `null` ⇒ `NullPointerException`. `newarray` com tamanho negativo ⇒ `NegativeArraySizeException`. `aastore` verifica compatibilidade de tipo (`ArrayStoreException`).

## String
Java usa UTF-16 (`char` de 16 bits). Escolha na fase 4:
- (a) armazenar `uint16_t[]` fiel ao Java (simples e correto para `charAt`/`length`);
- (b) Latin-1 compacto como a JVM (mais complexo).
Literais do constant pool estão em *modified UTF-8*: converta no momento da emissão e interne (`ldc` retorna sempre a mesma instância para o mesmo literal).

## I/O
`System.out` ⇒ shim que codifica UTF-16 → UTF-8 em `stdout`. Garanta flush ao sair e ordem correta com `stderr`.
