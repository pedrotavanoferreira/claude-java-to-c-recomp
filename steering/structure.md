# Estrutura do repositório

Módulos planejados (criar quando a implementação começar):
- `recomp/loader/`: leitura de class files (constant pool, métodos, atributos).
- `recomp/ir/`: IR intermediária (CFG, SSA a partir da pilha).
- `recomp/lower/`: lowering da IR para um subconjunto de C.
- `recomp/emit/`: emissão do texto C e mangling de símbolos.
- `runtime/`: runtime em C (objetos, arrays, strings, exceções, GC, shims do JDK).
- `tests/`: golden tests, diferenciais JVM × C, fuzz.

Responsabilidade de cada camada e fluxo de dados: `docs/architecture.md`.
