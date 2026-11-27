# Playbook de triagem

```
Falhou?
├─ O C não compila ───────────────► EMISSÃO (tipos, declarações, mangling, goto sobre inicialização)
├─ Compila, crasha (SIGSEGV/abort)
│   └─ ASan/UBSan aponta algo? ───► sim: RUNTIME ou UB no gerado (bounds, null, alinhamento)
│                                    não: pilha/locais errados, vtable/slot errado
├─ Roda, saída diferente
│   ├─ Só em ponto flutuante ─────► flags (-ffp-contract), conversões f2i/d2i, frem
│   ├─ Só em inteiros de borda ───► helpers ausentes (idiv, shifts, i2b/i2c)
│   ├─ Ordem de iteração/hash ────► NÃO DETERMINISMO (ver nondeterminism.md)
│   └─ Strings/encoding ──────────► UTF-16 vs UTF-8, modified UTF-8 do constant pool
├─ Exceção esperada não ocorreu ──► ponto de lançamento implícito faltando
└─ Trava/loop infinito ───────────► CFG: alvo de salto errado, handler mal ligado
```

## Evidências a coletar
1. Menor reprodução.
2. Saída JVM × C (`run_diff.sh`).
3. `javap -c` do método suspeito e o C gerado correspondente.
4. Resultado dos sanitizers.
