#!/usr/bin/env python3
"""Reduz um arquivo de entrada ao menor subconjunto de linhas que ainda reproduz a falha (ddmin).

O comando informado recebe o caminho de um arquivo candidato no lugar de {} e deve
retornar código != 0 quando a FALHA É REPRODUZIDA.

Exemplo:
  minimize_failure.py --input Main.java --cmd './reproduz.sh {}' --output Main.min.java
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


def fails(lines: list[str], cmd: str, suffix: str) -> bool:
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as fh:
        fh.writelines(lines)
        path = fh.name
    try:
        rc = subprocess.run(cmd.replace("{}", path), shell=True,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
    finally:
        Path(path).unlink(missing_ok=True)
    return rc != 0


def ddmin(lines: list[str], test) -> list[str]:
    n = 2
    while len(lines) >= 2:
        chunk = max(1, len(lines) // n)
        subsets = [lines[i:i + chunk] for i in range(0, len(lines), chunk)]
        reduced = False
        for i in range(len(subsets)):
            complement = [ln for j, s in enumerate(subsets) if j != i for ln in s]
            if complement and test(complement):
                lines, n, reduced = complement, max(n - 1, 2), True
                break
        if not reduced:
            if n >= len(lines):
                break
            n = min(len(lines), n * 2)
    return lines


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", required=True)
    ap.add_argument("--cmd", required=True, help="comando com {} no lugar do arquivo candidato")
    ap.add_argument("--output", help="onde salvar o resultado (padrão: <input>.min)")
    a = ap.parse_args()

    src = Path(a.input)
    lines = src.read_text(encoding="utf-8").splitlines(keepends=True)
    suffix = src.suffix
    if not fails(lines, a.cmd, suffix):
        print("erro: o arquivo original não reproduz a falha (cmd deve retornar != 0)", file=sys.stderr)
        return 1
    result = ddmin(lines, lambda c: fails(c, a.cmd, suffix))
    out = Path(a.output) if a.output else src.with_suffix(src.suffix + ".min")
    out.write_text("".join(result), encoding="utf-8")
    print(f"reduzido de {len(lines)} para {len(result)} linhas -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
