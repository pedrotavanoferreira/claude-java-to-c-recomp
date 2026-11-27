# Constant pool

Tags principais (JVMS §4.4): `Utf8`, `Integer`, `Float`, `Long`, `Double`, `Class`, `String`, `Fieldref`, `Methodref`, `InterfaceMethodref`, `NameAndType`, `MethodHandle`, `MethodType`, `Dynamic`, `InvokeDynamic`, `Module`, `Package`.

## Pegadinhas
- `Long` e `Double` ocupam **duas** entradas; o índice seguinte é inválido.
- Índices começam em 1.
- Strings no class file usam "modified UTF-8" (NUL codificado em 2 bytes; pares substitutos separados). Converta com cuidado ao emitir literais em C.
- `javap -v` mostra referências como `#12 = Methodref #5.#34 // java/lang/Object."<init>":()V`; o comentário `//` após a entrada é a forma resolvida e útil para scripts.

## Descritores
`I` int, `J` long, `F` float, `D` double, `Z` boolean, `B` byte, `C` char, `S` short, `V` void, `Lpkg/Nome;` referência, `[` prefixo de array. Exemplo: `(ILjava/lang/String;)[J`.
