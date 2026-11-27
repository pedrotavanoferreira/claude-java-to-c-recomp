#!/usr/bin/env python3
"""Gera um exemplo de vtables em C a partir de uma hierarquia simples em JSON.

Entrada (exemplo):
{
  "Animal": {"super": null,     "methods": ["speak", "name"]},
  "Dog":    {"super": "Animal", "methods": ["speak"]}
}
Regra: slots herdados mantêm o índice; métodos sobrescritos trocam a função; novos ganham slot novo.
"""
import argparse
import json
import sys


def build(classes: dict) -> dict[str, list[tuple[str, str]]]:
    tables: dict[str, list[tuple[str, str]]] = {}

    def resolve(name: str) -> list[tuple[str, str]]:
        if name in tables:
            return tables[name]
        info = classes[name]
        parent = info.get("super")
        slots = list(resolve(parent)) if parent else []
        for m in info.get("methods", []):
            fn = f"jc_{name}_{m}"
            for i, (mn, _) in enumerate(slots):
                if mn == m:
                    slots[i] = (m, fn)
                    break
            else:
                slots.append((m, fn))
        tables[name] = slots
        return slots

    for c in classes:
        resolve(c)
    return tables


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("json_file", help="arquivo JSON com a hierarquia (use - para stdin)")
    a = ap.parse_args()
    data = json.load(sys.stdin if a.json_file == "-" else open(a.json_file, encoding="utf-8"))
    tables = build(data)
    print("typedef void (*jrt_fn)(void);\n")
    for cls, slots in tables.items():
        print(f"/* {cls} */")
        for i, (m, _) in enumerate(slots):
            print(f"enum {{ JC_SLOT_{cls}_{m} = {i} }};")
        print(f"static const jrt_fn jc_{cls}_vtable[{len(slots)}] = {{")
        for m, fn in slots:
            print(f"    (jrt_fn){fn},")
        print("};\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
