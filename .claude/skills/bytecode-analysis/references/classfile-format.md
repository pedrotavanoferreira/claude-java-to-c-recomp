# Formato do class file (resumo)

Ordem dos campos (JVMS §4.1):
`magic (0xCAFEBABE)` · `minor_version` · `major_version` · `constant_pool_count` · `constant_pool[]` · `access_flags` · `this_class` · `super_class` · `interfaces[]` · `fields[]` · `methods[]` · `attributes[]`

## Major version
Java 8 = 52, 11 = 55, 17 = 61, 21 = 65.

## Atributos relevantes para o recompilador
- `Code`: bytecode, `max_stack`, `max_locals`, tabela de exceções, atributos internos.
- `StackMapTable`: tipos em alvos de salto (ver `stackmaptable.md`).
- `Exceptions`: `throws` declarado (informativo).
- `BootstrapMethods`: alvos de `invokedynamic`.
- `InnerClasses`, `NestHost`/`NestMembers`: acesso entre classes aninhadas (Java 11+).
- `Signature`, `RuntimeVisibleAnnotations`: ignoráveis na fase inicial.
- `LineNumberTable`/`LocalVariableTable`: úteis para depuração e nomes legíveis no C gerado.

## Ferramenta
`javap -v -p Classe.class` mostra tudo acima em texto.
