#!/usr/bin/env bash
# Executa o mesmo programa na JVM e no binário C e compara stdout e código de saída.
set -euo pipefail

usage() {
  cat <<'USAGE'
Uso: run_diff.sh <MainClass> <classpath> <binario-c> [-- args...]
Variáveis: TIMEOUT (segundos, padrão 10)
Saída: 0 = idêntico; 1 = divergência; 2 = erro de uso/ambiente.
USAGE
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" || $# -lt 3 ]]; then usage; exit 0; fi
main="$1"; cp="$2"; bin="$3"; shift 3
[[ "${1:-}" == "--" ]] && shift
command -v java >/dev/null 2>&1 || { echo "erro: java não encontrado" >&2; exit 2; }
[[ -x "$bin" ]] || { echo "erro: binário não executável: $bin" >&2; exit 2; }

tmo="${TIMEOUT:-10}"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
export LC_ALL=C TZ=UTC

set +e
timeout "$tmo" java -cp "$cp" "$main" "$@" >"$tmp/jvm.out" 2>"$tmp/jvm.err"; jvm_rc=$?
timeout "$tmo" "$bin" "$@" >"$tmp/c.out" 2>"$tmp/c.err"; c_rc=$?
set -e

status=0
if ! cmp -s "$tmp/jvm.out" "$tmp/c.out"; then
  echo "DIVERGÊNCIA em stdout:"; diff -u "$tmp/jvm.out" "$tmp/c.out" | head -n 40 || true
  status=1
fi
if [[ "$jvm_rc" != "$c_rc" ]]; then
  echo "DIVERGÊNCIA no código de saída: JVM=$jvm_rc C=$c_rc"; status=1
fi
[[ $status -eq 0 ]] && echo "OK: saídas idênticas (rc=$jvm_rc)"
exit $status
