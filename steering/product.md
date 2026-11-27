# Produto

## Objetivo
Converter bytecode Java (.class/.jar) em código C compilável, ligado a um runtime mínimo, preservando o comportamento observável do programa.
TODO(owner): motivação principal (performance / remover a JVM / portabilidade / análise).

## Usuários
- Quem quer executar programas Java sem JVM em alvos restritos.
- Quem quer analisar/auditar o programa em C resultante.

## Critérios de sucesso
- Programas de teste produzem a mesma saída (stdout e código de saída) na JVM e no binário C.
- O C gerado compila sem warnings com `-Wall -Wextra` e passa em ASan/UBSan.
- Cada fase do `docs/roadmap.md` tem suite de testes verde.

## Não-objetivos (fase inicial)
- Class loading dinâmico, reflection arbitrária, JNI arbitrário, `invokedynamic` complexo.
- Paridade de desempenho com o JIT da HotSpot.
- Suporte a toda a biblioteca padrão do JDK (somente o subconjunto priorizado em `skills/stdlib-and-jni-shims`).
