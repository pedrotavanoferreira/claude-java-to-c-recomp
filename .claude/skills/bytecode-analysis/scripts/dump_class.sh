#!/usr/bin/env bash
# Mostra o bytecode detalhado de uma classe de um .jar ou diretório de classes.
set -euo pipefail

usage() {
  cat <<'USAGE'
Uso: dump_class.sh <jar|dir> <nome.da.Classe> [--private]
Executa: javap -c -p -v -constants no classpath informado.
USAGE
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" || $# -lt 2 ]]; then usage; exit 0; fi
command -v javap >/dev/null 2>&1 || { echo "erro: javap não encontrado (instale um JDK)" >&2; exit 1; }

cp="$1"; cls="$2"
[[ -e "$cp" ]] || { echo "erro: caminho não existe: $cp" >&2; exit 1; }
javap -c -p -v -constants -cp "$cp" "$cls"
