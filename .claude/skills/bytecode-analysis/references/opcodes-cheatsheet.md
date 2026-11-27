# Opcodes: resumo por grupo

Fonte normativa: JVMS (The Java Virtual Machine Specification), capítulo 6. Confirme detalhes lá.

| Grupo | Opcodes (exemplos) | Efeito |
|---|---|---|
| Constantes | `iconst_<n>`, `bipush`, `sipush`, `ldc`, `ldc_w`, `ldc2_w`, `aconst_null` | empilha constante |
| Locais | `iload`, `lload`, `fload`, `dload`, `aload`, `istore`..., `iinc` | local ↔ pilha |
| Arrays | `iaload`, `aaload`, `iastore`, `arraylength`, `newarray`, `anewarray`, `multianewarray` | acesso e criação (checagem de bounds/null) |
| Pilha | `pop`, `pop2`, `dup`, `dup_x1`, `dup_x2`, `dup2`, `swap` | manipula pilha (cuidado com categorias 1/2) |
| Aritmética | `iadd`, `isub`, `imul`, `idiv`, `irem`, `ineg`, `ishl`, `ishr`, `iushr`, `iand`, `ior`, `ixor` (+ l/f/d) | operações; `idiv`/`irem` podem lançar |
| Conversão | `i2l`, `i2f`, `l2i`, `f2i`, `d2l`, `i2b`, `i2c`, `i2s` | `f2i`/`d2i`/`f2l`/`d2l` saturam; NaN→0 |
| Comparação | `lcmp`, `fcmpl`, `fcmpg`, `dcmpl`, `dcmpg` | resultado -1/0/1; NaN depende de `l`/`g` |
| Saltos | `ifeq`..., `if_icmp<cond>`, `if_acmp<cond>`, `ifnull`, `ifnonnull`, `goto` | controle de fluxo |
| Switch | `tableswitch`, `lookupswitch` | salto multiponto |
| Chamadas | `invokestatic`, `invokespecial`, `invokevirtual`, `invokeinterface`, `invokedynamic` | ver `skills/jvm-to-c-mapping` |
| Objetos | `new`, `getfield`, `putfield`, `getstatic`, `putstatic`, `checkcast`, `instanceof` | acesso e checagem de tipo |
| Retorno/erro | `ireturn`..., `return`, `athrow` | retorna ou lança |
| Sincronização | `monitorenter`, `monitorexit` | monitores |
| Estendido | `wide`, `jsr`/`ret` (obsoletos) | índices largos |

## Observação
`long` e `double` ocupam duas posições de pilha/locais ("categoria 2"); `dup2`, `pop2` etc. se comportam de forma diferente conforme a categoria dos valores.
