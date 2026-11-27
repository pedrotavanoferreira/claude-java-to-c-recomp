# java-to-c-recomp

Recompilador estático de **Java (bytecode .class/.jar) para C**, com runtime mínimo em C.
Pipeline: `loader → IR → lowering → emissão C → runtime`. Detalhes em `docs/architecture.md`.

> Premissas adotadas (ajuste em `steering/tech.md`): Java 21, C17, Linux x86_64, tooling em Python 3.11+.
> Itens marcados `TODO(owner)` dependem de decisão do Pedro.

## Comandos
TODO(owner): confirmar nomes quando o tooling existir.
- Inventário de bytecode: `python .claude/skills/bytecode-analysis/scripts/opcode_histogram.py app.jar`
- Recompilar (alvo): `python -m recomp build app.jar -o out/`  <!-- TODO(owner) -->
- Compilar C gerado: `bash .claude/skills/build-and-toolchain/scripts/build_generated.sh out/`
- Teste diferencial: `bash .claude/skills/differential-testing/scripts/run_diff.sh <MainClass> <classpath> <binario>`
- Sanitizers: `bash .claude/skills/runtime-memory-gc/scripts/run_with_sanitizers.sh out/*.c`
- Validar skills: `python .claude/skills/writing-skills-meta/scripts/validate_skills.py`

## Mapa do repositório
- `steering/` contexto persistente (produto, tecnologia, estrutura, convenções, contrato de semântica, quality gates)
- `docs/` arquitetura, roadmap, ADRs, glossário
- `specs/` especificações por funcionalidade (`_template/` = requirements, design, tasks)
- `tests/` estratégia e casos de teste
- `.claude/skills/` conhecimento procedural (cada skill com `references/` e `scripts/`)
- `.claude/agents/` subagentes; `.claude/commands/` slash commands

## Regras invioláveis
1. **Nunca editar à mão o C gerado.** Corrija o gerador ou o runtime.
2. **Mudança de semântica exige ADR** (`docs/adr/`) e atualização de `steering/semantics-contract.md`.
3. **Todo bug corrigido ganha teste de regressão** em `tests/`.
4. **Nada de comportamento indefinido (UB) em C gerado ou runtime**; rode sanitizers antes de concluir.
5. **Não invente APIs, flags ou opcodes.** Se não tiver certeza, verifique com `javap`/documentação e sinalize a incerteza.
6. Um fato vive em um só lugar; os demais arquivos apontam para ele.

## Fluxo de trabalho
spec (`specs/`) → testes primeiro → implementação → teste diferencial JVM × C → sanitizers → atualizar docs/ADR.
Comece sempre pela menor fatia vertical: uma classe com `static int` e aritmética rodando ponta a ponta.

## Skills (carregue sob demanda)
| Skill | Use quando |
|---|---|
| `bytecode-analysis` | inspecionar .class/.jar, contar opcodes, mapear dependências |
| `jvm-to-c-mapping` | decidir tipos, layout de objetos, dispatch, mangling, semântica de inteiros/floats |
| `control-flow-and-exceptions` | CFG, pilha→SSA, try/catch/finally, athrow |
| `runtime-memory-gc` | alocação, GC, strings/arrays, threads e monitores |
| `stdlib-and-jni-shims` | APIs do JDK sem shim, lambdas/invokedynamic, reflection |
| `differential-testing` | comparar saída JVM × C, fuzz, minimizar falhas |
| `build-and-toolchain` | flags, cross-compile, builds reprodutíveis |
| `debugging-recomp` | triagem de divergências e bisseção por classe/método |
| `writing-skills-meta` | criar ou manter skills neste repositório |

## Steering
`steering/product.md` · `steering/tech.md` · `steering/structure.md` · `steering/conventions.md` · `steering/semantics-contract.md` · `steering/quality-gates.md`
