#!/usr/bin/env bash
# Compila o C gerado (dir) + runtime em um binário.
set -euo pipefail

usage() {
  cat <<'USAGE'
Uso: build_generated.sh <dir-com-c-gerado> [-o binario] [--debug] [--cc gcc|clang]
Compila <dir>/*.c e runtime/*.c (se existir) com as flags de steering/tech.md.
USAGE
}

dir=""; out="a.out"; debug=0; cc="${CC:-gcc}"
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    -o) out="$2"; shift 2 ;;
    --debug) debug=1; shift ;;
    --cc) cc="$2"; shift 2 ;;
    *) dir="$1"; shift ;;
  esac
done
[[ -n "$dir" && -d "$dir" ]] || { usage; exit 2; }
command -v "$cc" >/dev/null 2>&1 || { echo "erro: compilador '$cc' não encontrado" >&2; exit 1; }

shopt -s nullglob
srcs=("$dir"/*.c)
rt=(runtime/*.c)
[[ ${#srcs[@]} -gt 0 ]] || { echo "erro: nenhum .c em $dir" >&2; exit 1; }

flags=(-std=c17 -fwrapv -fno-strict-aliasing -ffp-contract=off -Wall -Wextra -Wpedantic)
if [[ $debug -eq 1 ]]; then
  flags+=(-O0 -g -fsanitize=address,undefined -fno-omit-frame-pointer)
else
  flags+=(-O2)
fi
inc=(-I"$dir"); [[ -d runtime/include ]] && inc+=(-Iruntime/include)

"$cc" "${flags[@]}" "${inc[@]}" "${srcs[@]}" "${rt[@]}" -o "$out" -lm -lpthread
echo "ok: $out"
