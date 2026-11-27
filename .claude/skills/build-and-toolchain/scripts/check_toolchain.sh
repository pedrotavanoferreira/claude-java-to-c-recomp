#!/usr/bin/env bash
# Verifica as ferramentas necessárias e imprime versões.
set -euo pipefail

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  echo "Uso: check_toolchain.sh   (verifica java, javap, javac, gcc, clang, python3, dot, valgrind)"; exit 0
fi

missing=0
check() {
  local tool="$1" required="$2"
  if command -v "$tool" >/dev/null 2>&1; then
    printf '%-10s ok   %s\n' "$tool" "$("$tool" --version 2>&1 | head -n1 || true)"
  else
    printf '%-10s FALTA%s\n' "$tool" "$([[ $required == req ]] && echo ' (obrigatório)' || echo ' (opcional)')"
    [[ $required == req ]] && missing=1
  fi
}
check java req; check javap req; check javac req
check python3 req
check gcc req; check clang opt
check dot opt; check valgrind opt
exit $missing
