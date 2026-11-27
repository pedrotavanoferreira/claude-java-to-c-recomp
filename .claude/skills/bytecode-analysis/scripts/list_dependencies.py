#!/usr/bin/env python3
"""Lista classes referenciadas (Method/Field/class) por um .jar, agrupadas por pacote.

Aproximação: lê os comentários '// Method pkg/Cls.nome:desc' da saída de `javap -c`.
"""
import argparse
import collections
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

REF_RE = re.compile(r"//\s+(?:Method|InterfaceMethod|Field|class)\s+(?:\")?([\w/$\[]+?)(?:\")?[.:\s]")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("jar")
    ap.add_argument("--jdk-only", action="store_true", help="mostrar apenas java/ e javax/")
    args = ap.parse_args()

    if shutil.which("javap") is None:
        print("erro: javap não encontrado (instale um JDK)", file=sys.stderr)
        return 1

    refs: collections.Counter[str] = collections.Counter()
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(args.jar) as zf:
            classes = [n for n in zf.namelist() if n.endswith(".class")]
            zf.extractall(tmp, classes)
        for name in classes:
            out = subprocess.run(["javap", "-c", "-p", str(Path(tmp) / name)],
                                 capture_output=True, text=True)
            for line in out.stdout.splitlines():
                m = REF_RE.search(line)
                if m:
                    refs[m.group(1).lstrip("[")] += 1

    by_pkg: dict[str, list[tuple[str, int]]] = collections.defaultdict(list)
    for cls, n in refs.items():
        if args.jdk_only and not cls.startswith(("java/", "javax/")):
            continue
        pkg = cls.rsplit("/", 1)[0] if "/" in cls else "(default)"
        by_pkg[pkg].append((cls, n))

    for pkg in sorted(by_pkg):
        print(f"[{pkg}]")
        for cls, n in sorted(by_pkg[pkg], key=lambda x: -x[1]):
            print(f"  {cls}  ({n})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
