#!/usr/bin/env bash
# Relata vazamentos de um binário usando LeakSanitizer (se compilado com ASan) ou valgrind.
set -euo pipefail

usage() {
  cat <<'USAGE'
Uso: leak_report.sh <binario> [args...]
Usa valgrind se disponível; caso contrário, executa com ASAN_OPTIONS=detect_leaks=1
(o binário precisa ter sido compilado com -fsanitize=address).
USAGE
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" || $# -lt 1 ]]; then usage; exit 0; fi
bin="$1"; shift
[[ -x "$bin" ]] || { echo "erro: binário não executável: $bin" >&2; exit 1; }

if command -v valgrind >/dev/null 2>&1; then
  valgrind --leak-check=full --show-leak-kinds=definite,possible --error-exitcode=3 "$bin" "$@"
else
  echo "valgrind não encontrado; usando LeakSanitizer" >&2
  ASAN_OPTIONS=detect_leaks=1 "$bin" "$@"
fi
