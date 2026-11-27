#!/usr/bin/env python3
"""Conta a frequência de opcodes em todas as classes de um .jar (via javap -c)."""
import argparse
import collections
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

OPCODE_RE = re.compile(r"^\s+\d+:\s+([a-z_0-9]+)\b")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("jar", help="caminho do .jar")
    ap.add_argument("--top", type=int, default=0, help="mostrar só os N mais frequentes")
    args = ap.parse_args()

    if shutil.which("javap") is None:
        print("erro: javap não encontrado (instale um JDK)", file=sys.stderr)
        return 1

    counts: collections.Counter[str] = collections.Counter()
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(args.jar) as zf:
            classes = [n for n in zf.namelist() if n.endswith(".class")]
            zf.extractall(tmp, classes)
        for name in sorted(classes):
            out = subprocess.run(
                ["javap", "-c", "-p", str(Path(tmp) / name)],
                capture_output=True, text=True,
            )
            if out.returncode != 0:
                print(f"aviso: falha em {name}: {out.stderr.strip()}", file=sys.stderr)
                continue
            for line in out.stdout.splitlines():
                m = OPCODE_RE.match(line)
                if m:
                    counts[m.group(1)] += 1

    total = sum(counts.values())
    rows = counts.most_common(args.top or None)
    print(f"{'opcode':<22}{'contagem':>10}{'%':>8}")
    for op, n in rows:
        print(f"{op:<22}{n:>10}{100 * n / total:>7.1f}%")
    print(f"\ntotal de instruções: {total} em {len(classes)} classes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
