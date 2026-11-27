# Blocos básicos e CFG

## Líderes de bloco
1. Offset 0 do método.
2. Alvo de qualquer salto (`if*`, `goto`, `tableswitch`, `lookupswitch`).
3. Instrução seguinte a um salto condicional, `goto`, switch, return ou `athrow`.
4. Início de cada handler (`target` da tabela de exceções) e limites `from`/`to` das regiões protegidas.

## Arestas
- `if*`: alvo e fall-through.
- `goto`: só o alvo.
- switch: um por caso + `default`.
- `return`/`athrow`: sem sucessor normal (mas `athrow` pode ir para handler).
- Região protegida: aresta excepcional de cada bloco dentro de `[from, to)` para o handler cujo tipo casa (ordem da tabela importa: o primeiro que casa vence).

## Emissão em C
Cada bloco vira um rótulo (`L_<offset>:`); saltos viram `goto`. Para código estruturado (while/for) é possível reconstruir loops depois, mas **não é necessário** para corretude.

## Ferramenta
`scripts/cfg_dot.py` gera o grafo em DOT (arestas excepcionais tracejadas).
