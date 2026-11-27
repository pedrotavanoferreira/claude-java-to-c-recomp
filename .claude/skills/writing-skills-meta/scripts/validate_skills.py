#!/usr/bin/env python3
"""Valida as skills em .claude/skills: frontmatter, tamanho, links e permissões de execução."""
import argparse
import os
import re
import sys
from pathlib import Path

MAX_LINES = 150
LINK_RE = re.compile(r"`((?:references|scripts)/[\w./-]+)`")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def validate(skill_dir: Path) -> list[str]:
    errs: list[str] = []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir.name}: SKILL.md ausente"]
    text = md.read_text(encoding="utf-8")
    fm = parse_frontmatter(text)
    if fm is None:
        errs.append(f"{skill_dir.name}: frontmatter ausente")
    else:
        if fm.get("name") != skill_dir.name:
            errs.append(f"{skill_dir.name}: 'name' ({fm.get('name')!r}) difere do diretório")
        if not fm.get("description"):
            errs.append(f"{skill_dir.name}: 'description' vazia")
    n = len(text.splitlines())
    if n >= MAX_LINES:
        errs.append(f"{skill_dir.name}: SKILL.md com {n} linhas (limite {MAX_LINES})")
    for sub in ("references", "scripts"):
        d = skill_dir / sub
        if not d.is_dir() or not any(d.iterdir()):
            errs.append(f"{skill_dir.name}: diretório '{sub}/' ausente ou vazio")
    for rel in LINK_RE.findall(text):
        if not (skill_dir / rel).exists():
            errs.append(f"{skill_dir.name}: link quebrado -> {rel}")
    scripts = skill_dir / "scripts"
    if scripts.is_dir() and os.name == "posix":
        for s in scripts.iterdir():
            if s.suffix in (".sh", ".py") and not os.access(s, os.X_OK):
                errs.append(f"{skill_dir.name}: {s.name} sem permissão de execução")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".claude/skills", help="diretório das skills")
    a = ap.parse_args()
    root = Path(a.root)
    if not root.is_dir():
        print(f"erro: {root} não existe", file=sys.stderr)
        return 2
    all_errs: list[str] = []
    dirs = sorted(p for p in root.iterdir() if p.is_dir())
    for d in dirs:
        all_errs += validate(d)
    for e in all_errs:
        print("ERRO:", e)
    print(f"{len(dirs)} skills verificadas, {len(all_errs)} problemas")
    return 1 if all_errs else 0


if __name__ == "__main__":
    sys.exit(main())
