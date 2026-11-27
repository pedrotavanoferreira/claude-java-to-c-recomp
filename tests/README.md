# Estratégia de testes

1. **Golden tests**: para cada .class de entrada, o C gerado é comparado byte a byte com um arquivo esperado (garante determinismo).
2. **Testes diferenciais**: o mesmo programa roda na JVM e no binário C; comparamos stdout e código de saída. Ver `skills/differential-testing`.
3. **Fuzz**: gerar entradas/programas pequenos e comparar JVM × C. Ver `skills/differential-testing/references/fuzzing-guide.md`.
4. **Sanitizers**: toda suite roda também com ASan/UBSan.

## Layout sugerido
- `tests/programs/<nome>/Main.java`: programa de teste (um comportamento por programa)
- `tests/golden/`: saídas C esperadas
- `tests/known-divergences.md`: divergências aceitas, com justificativa e link para ADR
