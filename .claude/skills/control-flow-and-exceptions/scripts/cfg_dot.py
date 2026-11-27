#!/usr/bin/env python3
"""Exporta o CFG de um método (via javap -c) em formato Graphviz DOT.

Exemplo:
  cfg_dot.py --cp app.jar --class pkg.Main --method main > cfg.dot
  dot -Tpng cfg.dot -o cfg.png
"""
import argparse
import re
import shutil
import subprocess
import sys

INSN_RE = re.compile(r"^\s+(\d+):\s+([a-z]\w*)\s*(.*)$")
SWITCH_ENTRY_RE = re.compile(r"^\s+(?:default|-?\d+):\s+(\d+)\s*$")
EXC_RE = re.compile(r"^\s+(\d+)\s+(\d+)\s+(\d+)\s+(.*)$")
TERMINATORS = ("return", "ireturn", "lreturn", "freturn", "dreturn", "areturn", "athrow")


def method_body(text: str, name: str) -> list[str]:
    lines = text.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if re.match(r"^  \S.*\(.*\)", ln) and re.search(rf"\b{re.escape(name)}\(", ln):
            start = i
            break
    if start is None:
        raise SystemExit(f"método '{name}' não encontrado")
    body = []
    for ln in lines[start + 1:]:
        if re.match(r"^  \S", ln) and not ln.strip().startswith(("Code:", "Exception table:")):
            break
        body.append(ln)
    return body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cp", required=True, help="classpath (jar ou diretório)")
    ap.add_argument("--class", dest="cls", required=True, help="nome da classe (pkg.Cls)")
    ap.add_argument("--method", required=True, help="nome do método (primeira ocorrência)")
    a = ap.parse_args()

    if shutil.which("javap") is None:
        print("erro: javap não encontrado (instale um JDK)", file=sys.stderr)
        return 1
    out = subprocess.run(["javap", "-c", "-p", "-cp", a.cp, a.cls], capture_output=True, text=True)
    if out.returncode != 0:
        print(out.stderr, file=sys.stderr)
        return 1

    body = method_body(out.stdout, a.method)
    insns: list[tuple[int, str, str]] = []
    targets: dict[int, list[int]] = {}
    handlers: list[tuple[int, int, int, str]] = []
    in_switch_for: int | None = None
    in_exc = False

    for ln in body:
        if ln.strip().startswith("Exception table:"):
            in_exc = True
            continue
        if in_exc:
            m = EXC_RE.match(ln)
            if m:
                handlers.append((int(m[1]), int(m[2]), int(m[3]), m[4].strip()))
            continue
        m = INSN_RE.match(ln)
        if m:
            off, op, rest = int(m[1]), m[2], m[3].split("//")[0].strip()
            insns.append((off, op, rest))
            in_switch_for = off if op in ("tableswitch", "lookupswitch") else None
            if op.startswith("if") or op.startswith("goto"):
                tok = rest.split()
                if tok and tok[0].isdigit():
                    targets[off] = [int(tok[0])]
            continue
        m = SWITCH_ENTRY_RE.match(ln)
        if m and in_switch_for is not None:
            targets.setdefault(in_switch_for, []).append(int(m[1]))

    if not insns:
        print("método sem código (abstrato/nativo?)", file=sys.stderr)
        return 1

    offsets = [i[0] for i in insns]
    leaders = {offsets[0]}
    for idx, (off, op, _) in enumerate(insns):
        if off in targets:
            leaders.update(targets[off])
        if (off in targets or op in TERMINATORS) and idx + 1 < len(insns):
            leaders.add(insns[idx + 1][0])
    for f, t, h, _ in handlers:
        leaders.update((f, t, h))
    leaders = {x for x in leaders if x in set(offsets)}

    blocks: list[list[tuple[int, str, str]]] = []
    for insn in insns:
        if insn[0] in leaders or not blocks:
            blocks.append([])
        blocks[-1].append(insn)

    def bid(off: int) -> str:
        return f"B{off}"

    print("digraph cfg {\n  node [shape=box, fontname=monospace];")
    for blk in blocks:
        label = "\\l".join(f"{o}: {op} {r}".replace('"', "'") for o, op, r in blk) + "\\l"
        print(f'  {bid(blk[0][0])} [label="{label}"];')
    for idx, blk in enumerate(blocks):
        last_off, last_op, _ = blk[-1]
        succ = list(targets.get(last_off, []))
        falls = last_op not in TERMINATORS and not last_op.startswith("goto") and last_op not in ("tableswitch", "lookupswitch")
        if falls and idx + 1 < len(blocks):
            succ.append(blocks[idx + 1][0][0])
        for s in dict.fromkeys(succ):
            print(f"  {bid(blk[0][0])} -> {bid(s)};")
        for f, t, h, typ in handlers:
            if any(f <= o < t for o, _, _ in blk):
                print(f'  {bid(blk[0][0])} -> {bid(h)} [style=dashed, color=red, label="{typ}"];')
    print("}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
