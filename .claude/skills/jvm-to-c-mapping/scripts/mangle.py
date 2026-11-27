#!/usr/bin/env python3
"""Mangling determinístico de símbolos Java -> C (esquema jc_*).

Exemplos:
  mangle.py java/lang/String charAt '(I)C'
  mangle.py --check lista.txt     # linhas: owner nome descritor
  mangle.py --selftest
"""
import argparse
import re
import sys

ESC = {"/": "_", "_": "_1", ";": "_2", "[": "_3"}


def escape(s: str) -> str:
    out = []
    for ch in s:
        if ch in ESC:
            out.append(ESC[ch])
        elif ch.isascii() and ch.isalnum():
            out.append(ch)
        else:
            out.append("_0%04x" % ord(ch))
    return "".join(out)


def split_desc(desc: str) -> tuple[str, str]:
    m = re.fullmatch(r"\((.*)\)(.+)", desc)
    if not m:
        raise ValueError(f"descritor inválido: {desc!r}")
    return m.group(1), m.group(2)


def mangle(owner: str, name: str, desc: str, with_ret: bool = False) -> str:
    args, ret = split_desc(desc)
    sym = f"jc_{escape(owner)}_{escape(name)}__{escape(args)}"
    if with_ret:
        sym += f"__r{escape(ret)}"
    return sym


def check(path: str) -> int:
    seen: dict[str, str] = {}
    collisions = 0
    with open(path, encoding="utf-8") as fh:
        for ln, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            owner, name, desc = line.split()
            key = f"{owner}.{name}{desc}"
            sym = mangle(owner, name, desc)
            if sym in seen and seen[sym] != key:
                collisions += 1
                print(f"colisão: {sym}\n  {seen[sym]}\n  {key}\n  -> use with_ret=True para ambos")
            seen[sym] = key
    print(f"{len(seen)} símbolos, {collisions} colisões")
    return 1 if collisions else 0


def selftest() -> int:
    cases = [
        (("java/lang/String", "charAt", "(I)C"), "jc_java_lang_String_charAt__I"),
        (("a/B_c", "<init>", "()V"), "jc_a_B_1c__0003cinit_0003e__"),
        (("p/Q", "m", "([Ljava/lang/String;)V"), "jc_p_Q_m___3Ljava_lang_String_2"),
    ]
    ok = True
    for args, want in cases:
        got = mangle(*args)
        if got != want:
            ok = False
            print(f"FALHOU: {args} -> {got} (esperado {want})")
    print("selftest ok" if ok else "selftest com falhas")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("owner", nargs="?")
    ap.add_argument("name", nargs="?")
    ap.add_argument("desc", nargs="?")
    ap.add_argument("--with-ret", action="store_true", help="inclui o tipo de retorno no símbolo")
    ap.add_argument("--check", metavar="ARQUIVO", help="detecta colisões em uma lista de métodos")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.check:
        return check(a.check)
    if not (a.owner and a.name and a.desc):
        ap.print_help()
        return 2
    print(mangle(a.owner, a.name, a.desc, a.with_ret))
    return 0


if __name__ == "__main__":
    sys.exit(main())
