# Quality gates

Um merge só é aceito quando:
1. Testes unitários do tooling passam.
2. Suite diferencial (JVM × C) passa; divergências conhecidas estão listadas em `tests/known-divergences.md` com justificativa.
3. O C gerado compila sem warnings com `-Wall -Wextra -Wpedantic` em gcc e clang.
4. ASan + UBSan sem erros nos testes (`skills/runtime-memory-gc/scripts/run_with_sanitizers.sh`).
5. Bug corrigido ⇒ teste de regressão adicionado.
6. Mudança de semântica ⇒ ADR + atualização de `semantics-contract.md`.
7. `validate_skills.py` passa se skills foram alteradas.
