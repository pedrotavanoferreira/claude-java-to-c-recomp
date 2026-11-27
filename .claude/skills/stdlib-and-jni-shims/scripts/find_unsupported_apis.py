#!/usr/bin/env python3
"""Lista APIs do JDK (java/*, javax/*) usadas por um .jar e ainda sem shim.

Compara com references/supported-apis.txt. Aproximação baseada nos comentários de `javap -c`.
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

CALL_RE = re.compile(r'//\s+(?:Method|InterfaceMethod)\s+((?:java|javax)/[\w/$]+)\."?([\w<>$]+)"?:')
DEFAULT_LIST = Path(__file__).resolve().parent.parent / "references" / "supported-apis.txt"


def load_supported(path: Path) -> set[str]:
    items = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            items.add(line)
    return items


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("jar")
    ap.add_argument("--supported", type=Path, default=DEFAULT_LIST, help="lista de APIs suportadas")
    a = ap.parse_args()

    if shutil.which("javap") is None:
        print("erro: javap não encontrado (instale um JDK)", file=sys.stderr)
        return 1
    supported = load_supported(a.supported)

    used: collections.Counter[str] = collections.Counter()
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(a.jar) as zf:
            classes = [n for n in zf.namelist() if n.endswith(".class")]
            zf.extractall(tmp, classes)
        for name in classes:
            out = subprocess.run(["javap", "-c", "-p", str(Path(tmp) / name)],
                                 capture_output=True, text=True)
            for line in out.stdout.splitlines():
                m = CALL_RE.search(line)
                if m:
                    used[f"{m.group(1)}.{m.group(2)}"] += 1

    missing = [(api, n) for api, n in used.items()
               if api not in supported and api.rsplit(".", 1)[0] not in supported]
    if not missing:
        print("todas as APIs do JDK usadas possuem shim registrado")
        return 0
    print(f"{len(missing)} APIs sem shim (por frequência de uso):")
    for api, n in sorted(missing, key=lambda x: -x[1]):
        print(f"  {n:>5}  {api}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
