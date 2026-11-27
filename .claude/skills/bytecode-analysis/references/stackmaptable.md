# StackMapTable

Descreve o tipo de cada local e da pilha em **alvos de salto** e inícios de handlers. Existe desde class files versão 50+.

## Uso no recompilador
- Dá os tipos dos valores na entrada de cada bloco básico, o que evita inferência completa de tipos.
- Ajuda a declarar variáveis C com tipo correto (ex.: distinguir `int32_t` de ponteiro).

## Frames
`same`, `same_locals_1_stack_item`, `chop`, `append`, `full_frame` (JVMS §4.7.4). `javap -v` mostra `frame_type = ...` com locais e pilha.

## Cuidado
Código gerado por ofuscadores ou ferramentas antigas pode ter frames ausentes (versão < 50); nesse caso é preciso inferência de tipos por análise de fluxo de dados.
