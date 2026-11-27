#!/usr/bin/env bash
# Bisseção para achar a primeira classe (na ordem da lista) cuja inclusão faz o teste falhar.
#
# Uso: bisect_class.sh <lista-de-classes.txt>
# Variáveis obrigatórias:
#   RECOMP_CMD  comando que recompila usando a lista parcial; use {LIST} para o arquivo temporário
#               (classes NÃO listadas devem permanecer na versão de referência/JVM).
#   TEST_CMD    comando que retorna 0 se o teste PASSA e != 0 se FALHA.
# Premissa: o teste passa com 0 classes recompiladas e falha com todas (monotonicidade).
set -euo pipefail

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" || $# -lt 1 ]]; then
  sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'; exit 0
fi
list="$1"
[[ -f "$list" ]] || { echo "erro: lista não encontrada: $list" >&2; exit 2; }
: "${RECOMP_CMD:?defina RECOMP_CMD}"
: "${TEST_CMD:?defina TEST_CMD}"

mapfile -t classes < <(grep -v '^\s*$' "$list")
tmp="$(mktemp)"; trap 'rm -f "$tmp"' EXIT

passes_with_prefix() {  # $1 = número de classes recompiladas
  head -n "$1" "$list" | grep -v '^\s*$' > "$tmp"
  eval "${RECOMP_CMD//\{LIST\}/$tmp}" >/dev/null 2>&1
  if eval "$TEST_CMD" >/dev/null 2>&1; then return 0; else return 1; fi
}

lo=0; hi=${#classes[@]}
passes_with_prefix "$lo" || { echo "o teste já falha com 0 classes recompiladas: premissa violada" >&2; exit 2; }
if passes_with_prefix "$hi"; then echo "o teste passa com todas as classes: nada a bisseccionar"; exit 0; fi

while (( hi - lo > 1 )); do
  mid=$(( (lo + hi) / 2 ))
  if passes_with_prefix "$mid"; then lo=$mid; else hi=$mid; fi
done
echo "primeira classe que introduz a falha: ${classes[hi-1]} (posição $hi)"
