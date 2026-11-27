#!/usr/bin/env bash
# Compila arquivos C com ASan+UBSan (ou TSan) e executa o binário resultante.
set -euo pipefail

usage() {
  cat <<'USAGE'
Uso: run_with_sanitizers.sh [--tsan] [--cc gcc|clang] arquivo.c [arquivo.c ...] [-- args-do-programa]
Variáveis: EXTRA_CFLAGS (flags adicionais, ex.: "-Iruntime/include")
USAGE
}

mode="asan"; cc="${CC:-gcc}"; files=(); args=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    -h|--help) usage; exit 0 ;;
    --tsan) mode="tsan"; shift ;;
    --cc) cc="$2"; shift 2 ;;
    --) shift; args=("$@"); break ;;
    *) files+=("$1"); shift ;;
  esac
done
[[ ${#files[@]} -gt 0 ]] || { usage; exit 2; }
command -v "$cc" >/dev/null 2>&1 || { echo "erro: compilador '$cc' não encontrado" >&2; exit 1; }

if [[ "$mode" == "tsan" ]]; then san="-fsanitize=thread"; else san="-fsanitize=address,undefined"; fi
out="$(mktemp -t jrt_san_XXXXXX)"
trap 'rm -f "$out"' EXIT

# shellcheck disable=SC2086
"$cc" -std=c17 -O1 -g -fno-omit-frame-pointer -fno-sanitize-recover=undefined $san \
  -Wall -Wextra ${EXTRA_CFLAGS:-} "${files[@]}" -o "$out" -lm -lpthread
ASAN_OPTIONS="${ASAN_OPTIONS:-detect_leaks=1:abort_on_error=0}" \
UBSAN_OPTIONS="${UBSAN_OPTIONS:-print_stacktrace=1}" "$out" "${args[@]}"
