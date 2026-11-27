# invokedynamic

O alvo de cada call site é definido por um *bootstrap method* (atributo `BootstrapMethods`). Casos comuns:

| Bootstrap | Origem | Tratamento sugerido |
|---|---|---|
| `LambdaMetafactory.metafactory` | lambdas e method refs | gerar uma classe sintética que implementa a interface funcional; captura = campos |
| `StringConcatFactory.makeConcatWithConstants` | `"a" + x` (Java 9+) | expandir para sequência de appends em um buffer (receita de concatenação está nas constantes) |
| `ObjectMethods.bootstrap` | `equals/hashCode/toString` de records | gerar implementações diretas |
| `SwitchBootstraps.typeSwitch` | pattern matching (Java 21) | gerar cadeia de `instanceof` |

## Fluxo
1. Ler `BootstrapMethods` e os argumentos estáticos (MethodHandle, MethodType).
2. Para lambdas: criar classe sintética `jc_Lambda$<n>` com campo por captura e o método da interface chamando o alvo.
3. Bootstrap desconhecido ⇒ erro explícito listando a classe/método.

Referência: JVMS §6.5 `invokedynamic` e javadoc de `java.lang.invoke`.
