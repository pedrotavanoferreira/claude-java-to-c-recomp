---
name: bytecode-analysis
description: Inspect Java .class/.jar files (javap, constant pool, opcodes, StackMapTable), count opcode frequency and map class dependencies. Use before implementing support for a new construct or when sizing a recompilation target.
---
# bytecode-analysis

## Quando usar
- Dimensionar o trabalho: quais opcodes e classes o .jar realmente usa.
- Entender um método específico antes de implementar o lowering.
- Descobrir dependências do JDK que exigem shims.

## Fluxo
1. Inventário geral: `python scripts/opcode_histogram.py app.jar` (ordena opcodes por frequência; priorize os mais usados).
2. Dependências: `python scripts/list_dependencies.py app.jar` (classes/pacotes referenciados; marque os do JDK).
3. Inspeção detalhada de uma classe: `bash scripts/dump_class.sh app.jar pacote.Classe`.
4. Para interpretar a saída, consulte:
   - `references/opcodes-cheatsheet.md` (grupos de opcodes e efeito na pilha)
   - `references/classfile-format.md` (estrutura do arquivo)
   - `references/constant-pool.md` (tags e como `javap` as exibe)
   - `references/stackmaptable.md` (tipos em pontos de salto)
5. Registre achados em `specs/<feature>/design.md`, não em memória de conversa.

## Cuidados
- `javap` precisa estar no PATH (JDK instalado). Os scripts avisam se faltar.
- Saída de `javap` varia levemente entre versões do JDK; os scripts usam padrões tolerantes e a contagem é aproximada para `wide`/switches.
- Nunca presuma o conteúdo de um .jar sem rodar as ferramentas.
