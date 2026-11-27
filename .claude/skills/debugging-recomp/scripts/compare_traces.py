#!/usr/bin/env python3
"""Compara dois arquivos de trace (uma linha por evento) e mostra a primeira divergência com contexto.

Formato esperado: qualquer texto por linha (ex.: "ENTER pkg/Cls.m", "iadd -> 42").
Use --ignore para descartar linhas por regex (ex.: endereços, timestamps).
"""
import argparse
import re
import sys


def load(path: str, ignore: re.Pattern | None) -> list[str]:
    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = [ln.rstrip("\n") for ln in fh]
    return [ln for ln in lines if not (ignore and ignore.search(ln))]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("a", help="trace da JVM")
    ap.add_argument("b", help="trace do binário C")
    ap.add_argument("--context", type=int, default=3, help="linhas de contexto antes da divergência")
    ap.add_argument("--ignore", help="regex de linhas a ignorar")
    args = ap.parse_args()

    ign = re.compile(args.ignore) if args.ignore else None
    a, b = load(args.a, ign), load(args.b, ign)

    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            lo = max(0, i - args.context)
            print(f"primeira divergência na linha {i + 1}\n")
            for j in range(lo, i):
                print(f"   {j + 1:>6} | {a[j]}")
            print(f" A {i + 1:>6} | {a[i]}")
            print(f" B {i + 1:>6} | {b[i]}")
            return 1
    if len(a) != len(b):
        shorter, longer = ("A", "B") if len(a) < len(b) else ("B", "A")
        print(f"traces idênticos até o fim de {shorter}; {longer} tem {abs(len(a) - len(b))} linhas extras")
        return 1
    print(f"traces idênticos ({len(a)} linhas)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
