# Layout de objetos

```c
typedef struct jrt_class jrt_class;        /* metadados + vtable */
typedef struct jrt_obj { const jrt_class *cls; /* + header de GC/monitor se houver */ } jrt_obj;

/* classe Dog extends Animal { int age; } */
struct jc_Dog { jrt_obj base; /* herda campos de Animal primeiro */ int32_t age; };
```

## Regras
- O primeiro membro é sempre o cabeçalho (`jrt_obj`), permitindo cast seguro para o tipo base.
- Campos da superclasse vêm primeiro, na ordem de declaração; alinhamento natural do C.
- Campos estáticos: variáveis globais C com símbolo mangled + flag de inicialização (`<clinit>` sob demanda).
- Arrays: `struct { jrt_obj base; int32_t length; T data[]; }` (flexible array member).
- `instanceof`/`checkcast`: use a tabela de superclasses/interfaces em `jrt_class` (ex.: `jrt_instanceof(obj, cls)`).

## Interfaces
Duas abordagens comuns: itable por classe (busca por id de interface) ou tabela global seletor→método. Escolha via ADR quando chegar na fase 2.
