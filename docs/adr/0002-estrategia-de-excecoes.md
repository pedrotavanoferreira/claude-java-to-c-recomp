# ADR-0002: Estratégia de exceções

- Status: proposto
- Data: TODO(owner)

## Contexto
Java exige propagação de exceções entre frames. C não tem exceções nativas.

## Opções consideradas
1. **Retorno de status + exceção pendente**: cada chamada verifica `jrt_exc_pending()`. Previsível, portável, custo de checagens.
2. **setjmp/longjmp**: custo zero no caminho feliz, mas interage mal com otimizações e variáveis locais (`volatile`) e com GC.
3. **Tabelas de desenrolamento (unwind)**: complexidade alta, dependente de plataforma.

## Decisão
Proposta inicial: opção 1. TODO(owner): confirmar após protótipo da fase 3.

## Consequências
Código gerado maior; semântica de `finally` mais fácil de provar correta. Ver `skills/control-flow-and-exceptions/references/exceptions-strategies.md`.
