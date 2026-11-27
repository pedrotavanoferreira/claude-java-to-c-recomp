# Pilha → variáveis

## Abordagem simples (recomendada na fase 1)
Simule a pilha simbólica em cada bloco. Cada push gera um temporário C (`int32_t s12 = ...;`). Nas entradas de blocos com múltiplos predecessores, a pilha deve ter o mesmo formato (garantido pelo verificador/StackMapTable): materialize os valores em variáveis de pilha por posição (`stk0`, `stk1`, ...) antes do salto.

## Locais
Cada local `n` vira variável C `loc<n>`; o tipo vem do `StackMapTable` ou da primeira atribuição. Um mesmo slot pode ser reutilizado pelo javac com tipos diferentes em trechos distintos: declare variáveis por (slot, tipo).

## Categoria 2
`long`/`double` ocupam dois slots de pilha e de locais; no modelo simbólico trate-os como um valor com "largura 2" para que `dup2`, `pop2`, `dup_x2` funcionem.

## SSA completo
Só vale a pena se for otimizar. Insira φ nos pontos de junção e converta de volta para variáveis antes de emitir.
