#!/usr/bin/env python3
"""Räknar ord och meningslängd i en eller flera textfiler.

    textstat.py original.txt omskriven.txt [--max N] [--lines]

--max N   lista meningar som är längre än N ord
--lines   kontrollera att varje rad innehåller högst en mening (lättläst)

Med två eller fler filer visas ändringen i antal ord mellan den första och
den sista. Använd "-" för att läsa från stdin.
"""
import argparse
import re
import sys

WORD = re.compile(r"[^\W_]+(?:[-'’][^\W_]+)*", re.UNICODE)
# Meningsslut: . ! ? följt av blanksteg och versal/siffra/citattecken, eller radslut.
SENT_END = re.compile(r"(?<=[.!?])[\"'”’)\]]*\s+(?=[\"'“”‘(\[]?[A-ZÅÄÖÉÜ0-9])")
ABBR = re.compile(
    r"\b(t\.ex|bl\.a|d\.v\.s|m\.m|m\.fl|o\.s\.v|s\.k|f\.d|fr\.o\.m|t\.o\.m|dvs|osv|ca|kl|nr|inkl|exkl|tel|e\.g|i\.e|etc|Mr|Mrs|Dr|vs|No|Fig|approx)\.",
    re.IGNORECASE,
)
MARKUP = re.compile(r"^\s*(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+|>\s*)")


def words(text):
    return WORD.findall(text)


def sentences(text):
    out = []
    # Blankrader, rubriker och listpunkter bryter alltid en mening.
    for block in re.split(r"\n\s*\n", text):
        buf = []
        for line in block.splitlines():
            if MARKUP.match(line):
                if buf:
                    out.append(" ".join(buf))
                    buf = []
                out.append(MARKUP.sub("", line))
            else:
                buf.append(line.strip())
        if buf:
            out.append(" ".join(buf))
    result = []
    for chunk in out:
        protected = ABBR.sub(lambda m: m.group(0).replace(".", "\x00"), chunk)
        for s in SENT_END.split(protected):
            s = s.replace("\x00", ".").strip()
            if words(s):
                result.append(s)
    return result


def read(path):
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--max", type=int, default=None, dest="limit")
    ap.add_argument("--lines", action="store_true")
    args = ap.parse_args()

    counts = []
    for path in args.files:
        text = read(path)
        sents = sentences(text)
        lens = [len(words(s)) for s in sents]
        n = len(words(text))
        counts.append(n)
        mean = sum(lens) / len(lens) if lens else 0
        print(f"{path}: {n} ord, {len(text)} tecken, {len(sents)} meningar, "
              f"medel {mean:.1f}, max {max(lens, default=0)} ord/mening")
        if args.limit is not None:
            over = [(l, s) for l, s in zip(lens, sents) if l > args.limit]
            if over:
                print(f"  {len(over)} meningar över {args.limit} ord:")
                for l, s in over:
                    print(f"    [{l}] {s}")
            else:
                print(f"  inga meningar över {args.limit} ord")
        if args.lines:
            bad = []
            for i, line in enumerate(text.splitlines(), 1):
                body = MARKUP.sub("", line)
                if len(sentences(body)) > 1:
                    bad.append((i, line.strip()))
            if bad:
                print(f"  {len(bad)} rader med mer än en mening:")
                for i, line in bad:
                    print(f"    rad {i}: {line}")
            else:
                print("  högst en mening per rad")

    if len(counts) > 1 and counts[0]:
        change = (counts[-1] - counts[0]) / counts[0] * 100
        print(f"ändring: {counts[0]} -> {counts[-1]} ord ({change:+.0f} %)")


if __name__ == "__main__":
    main()
