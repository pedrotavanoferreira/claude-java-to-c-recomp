# Builds reprodutíveis

- Ordene entradas (classes, métodos, campos) antes de emitir; nunca dependa de ordem de dicionário/hash do SO.
- Não inclua timestamps, caminhos absolutos ou `__DATE__/__TIME__` no C gerado.
- Mesmo jar ⇒ mesmo C byte a byte (verificável com golden tests e `sha256sum`).
- Fixe versões do compilador e das flags no CI (`steering/tech.md`).
- Use `-ffile-prefix-map=$PWD=.` para evitar caminhos no binário.
