# Semântica numérica

Referência: JVMS §2.8–2.11 e §6.5. Confirme casos extremos lá.

## Inteiros
- `iadd/isub/imul`: wraparound (módulo 2^32). Em C, sinalizado que estoura é UB: use `-fwrapv` ou faça a conta em `uint32_t` e converta.
- `idiv/irem`: divisor 0 ⇒ `ArithmeticException`; `INT_MIN / -1 = INT_MIN` e `INT_MIN % -1 = 0` (em C é UB/trap em x86!). Helper obrigatório.
- Divisão trunca em direção a zero (igual a C99+).
- Shifts: `ishl/ishr/iushr` usam só os 5 bits baixos do deslocamento (`& 31`); `long` usa 6 bits (`& 63`). `ishr` é aritmético; `iushr` lógico. Em C, shift >= largura é UB.

## Ponto flutuante
- IEEE 754; `float` e `double` sem precisão estendida (x87). Prefira SSE2 em x86_64.
- `fcmpl/fcmpg/dcmpl/dcmpg`: diferem só no resultado com NaN (-1 ou +1).
- `frem/drem`: equivalente a `fmod` de C (sinal do dividendo), não ao resto IEEE.
- Conversões `f2i/d2i/f2l/d2l`: saturam em `MIN/MAX`, NaN → 0 (em C é UB fora do intervalo). Helper obrigatório.

## Conversões estreitas
`i2b`, `i2s`, `i2c` truncam e estendem; `l2i` pega os 32 bits baixos.

## Testes obrigatórios
Cobrir `INT_MIN`, `INT_MAX`, `-1`, `0`, NaN, ±Infinity, ±0.0 em `tests/programs/`.
