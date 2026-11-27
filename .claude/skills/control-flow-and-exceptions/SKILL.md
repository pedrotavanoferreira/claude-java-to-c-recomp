---
name: control-flow-and-exceptions
description: Build CFGs from bytecode, convert the operand stack to SSA/locals, and lower try/catch/finally/athrow to C. Use when implementing the IR, control-flow lowering or exception support.
---
# control-flow-and-exceptions

## Quando usar
Implementar blocos básicos, saltos, `switch`, conversão pilha→variáveis, handlers de exceção e `finally`.

## Fluxo
1. Visualizar o CFG de um método: `python scripts/cfg_dot.py --cp app.jar --class pkg.Cls --method nome > cfg.dot` (renderize com Graphviz: `dot -Tpng cfg.dot -o cfg.png`).
2. Divisão em blocos e arestas: `references/basic-blocks-and-cfg.md`.
3. Pilha → SSA/variáveis temporárias: `references/stack-to-ssa.md`.
4. Estratégia de exceções (siga o ADR-0002): `references/exceptions-strategies.md`.
5. `finally` e try-with-resources (javac duplica o bloco `finally`): `references/finally-and-try-with-resources.md`.
6. Teste cada construção com programa curto em `tests/programs/` e rode o teste diferencial.

## Regras
- Nunca use `goto` do C para sair de blocos de forma que pule inicializações de variáveis; declare temporários no topo da função.
- Exceção em `idiv`, acesso a array, `checkcast`, `getfield` em `null` etc. deve ser lançada no ponto exato da instrução.
