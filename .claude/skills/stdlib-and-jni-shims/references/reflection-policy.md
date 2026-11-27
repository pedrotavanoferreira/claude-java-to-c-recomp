# Reflection e class loading

Política inicial: **não suportado**. O recompilador deve falhar com mensagem clara ao ver `Class.forName`, `Method.invoke`, `ClassLoader`, `MethodHandles.Lookup` dinâmico, `Proxy`, serialização.

## Futuro (opcional)
- Reflection restrita: arquivo de configuração listando classes/métodos acessíveis (como o `reflect-config.json` do GraalVM Native Image) e geração de tabelas estáticas.
- `Class.getName()`, `getSimpleName()`, `X.class`: viáveis a partir de metadados em `jrt_class`.
