# Armadilhas comuns

1. `long`/`double` ocupam 2 slots de pilha/locais: `dup2`, `pop2`, `dup_x2` quebram se a largura for ignorada.
2. `char` é não sinalizado; `byte`/`short` são sinalizados: estender corretamente em `baload/caload`.
3. `INT_MIN / -1` e `% -1` fazem trap em x86 se feitos em C cru.
4. Shifts com contagem >= largura são UB em C; Java mascara.
5. `f2i`/`d2i` fora do intervalo ou NaN são UB em C; Java satura/zera.
6. `goto` do C que pula a inicialização de variável (especialmente VLAs) ⇒ declare tudo no topo.
7. Literais do constant pool em modified UTF-8 (NUL como `C0 80`, pares substitutos).
8. `invokespecial` para `super.m()` **não** pode passar pela vtable.
9. `<clinit>` deve rodar uma vez, na primeira utilização ativa da classe (e não no início do programa).
10. `finally` é duplicado pelo javac; não tente "deduplicar" sem provar equivalência.
11. Slots de locais reutilizados com tipos diferentes pelo javac.
12. `-ffast-math` ou FMA implícito muda resultados de ponto flutuante.
