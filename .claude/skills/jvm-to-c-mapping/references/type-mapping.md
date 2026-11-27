# Mapeamento de tipos

| Java | C | Observações |
|---|---|---|
| `boolean` | `uint8_t` (0/1) | `Z`; no bytecode vive como `int` |
| `byte` | `int8_t` | sinalizado; na pilha é estendido para `int32_t` |
| `short` | `int16_t` | idem |
| `char` | `uint16_t` | **não sinalizado**, UTF-16 |
| `int` | `int32_t` | wraparound exige `-fwrapv` ou helpers |
| `long` | `int64_t` | |
| `float` | `float` | IEEE 754; cuidado com `-ffast-math` (proibido) |
| `double` | `double` | idem |
| referência | `jrt_obj*` (ou `struct jc_X*`) | `NULL` = `null` |
| array | `jrt_array*` com `length` + dados | ver `object-layout.md` |

## Na pilha/locais
O bytecode trata `boolean/byte/short/char/int` como `int`. Ao emitir C, use `int32_t` para valores de pilha e converta (truncar/estender) em `bastore`, `i2b`, `i2c`, `i2s`, `baload` etc.

## Ponto flutuante
Compile com `-ffp-contract=off` para evitar FMA implícito que muda resultados em relação à JVM (strictfp é o padrão desde Java 17). TODO(owner): validar em cada plataforma alvo.
