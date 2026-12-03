#!/usr/bin/env python3
"""Räknar ord och meningslängd i en eller flera textfiler.

    textstat.py original.txt omskriven.txt [--max N] [--lines]

--max N   lista meningar som är längre än N ord
--lines   lista rader som innehåller mer än en mening (lättläst)

Med två eller fler filer visas ändringen i antal ord mellan den första och
den sista. Använd "-" för att läsa en fil från stdin.

Kodblock, inline-kod och länkadresser i markdown räknas inte. Skriptet är
gjort för språk som skiljer ord med blanksteg.

Meningsdelningen är en heuristik. En förkortning i listan nedan som står sist
i en mening ("... m.m. Nästa ...") slår ihop den meningen med nästa, och en
förkortning som saknas i listan delar meningen i två. Läs listan över flaggade
meningar i stället för att bara lita på antalet.

Slutkod: 0 när allt gick att mäta, 1 när en fil saknar text, 2 vid fel anrop.
"""
import argparse
import re
import sys

WORD = re.compile(r"[^\W_]+(?:[-'’][^\W_]+)*", re.UNICODE)
# Meningsslut: . ! ? och eventuellt citattecken/parentes, följt av blanksteg
# och därefter en bokstav eller siffra (även gemen, så att slarvigt skrivna
# meningar inte slinker igenom).
SENT_END = re.compile(r"(?<=[.!?])[\"'”’)\]*_]*\s+(?=[\"'“”‘(\[*_]*[^\W_])", re.UNICODE)
ABBR = re.compile(
    r"\b(t\.ex|bl\.a|d\.v\.s|m\.m|m\.fl|o\.s\.v|s\.k|f\.d|fr\.o\.m|t\.o\.m|p\.g\.a"
    r"|m\.a\.o|dvs|osv|ca|kl|nr|kap|jfr|resp|inkl|exkl|tel|tfn|enl|ev|forts"
    r"|e\.g|i\.e|etc|Mr|Mrs|Ms|Dr|vs|No|Fig|approx|cf)\.",
    re.IGNORECASE,
)
MARKUP = re.compile(r"^\s*(?:#{1,6}\s+|[-*+]\s+|\d+[.)]\s+|>\s*)")
FENCE = re.compile(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
IMAGE = re.compile(r"!\[([^\]]*)\]\([^)\s]*(?:\s+\"[^\"]*\")?\)")
LINK = re.compile(r"\[([^\]]*)\]\([^)\s]*(?:\s+\"[^\"]*\")?\)")
URL = re.compile(r"(?:https?://|www\.)\S+")


def clean(text):
    """Tar bort sådant som inte är löpande text. Radindelningen behålls."""
    text = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    text = INLINE_CODE.sub(" ", text)
    text = IMAGE.sub(r"\1", text)
    text = LINK.sub(r"\1", text)
    # En naken adress räknas som ett ord; avslutande skiljetecken står kvar.
    text = URL.sub(lambda m: "länk" + (m.group(0)[-1] if m.group(0)[-1] in ".!?,;:" else ""), text)
    return text


def words(text):
    return WORD.findall(text)


def split_sentences(chunk):
    protected = ABBR.sub(lambda m: m.group(0).replace(".", "\x00"), chunk)
    out = []
    for s in SENT_END.split(protected):
        s = s.replace("\x00", ".").strip()
        if words(s):
            out.append(s)
    return out


def sentences(cleaned):
    """Meningar i en text som redan gått genom clean()."""
    chunks = []
    # Blankrader, rubriker och listpunkter bryter alltid en mening.
    for block in re.split(r"\n\s*\n", cleaned):
        buf = []
        for line in block.splitlines():
            if MARKUP.match(line):
                if buf:
                    chunks.append(" ".join(buf))
                    buf = []
                chunks.append(MARKUP.sub("", line, count=1))
            else:
                buf.append(line.strip())
        if buf:
            chunks.append(" ".join(buf))
    result = []
    for chunk in chunks:
        result.extend(split_sentences(chunk))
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
    if args.files.count("-") > 1:
        ap.error('"-" (stdin) kan bara anges en gång')

    counts = []
    empty = False
    for path in args.files:
        try:
            raw = read(path)
        except OSError as e:
            ap.error(f"kan inte läsa {path}: {e.strerror}")
        text = clean(raw)
        sents = sentences(text)
        lens = [len(words(s)) for s in sents]
        n = sum(lens)
        counts.append(n)
        if n == 0:
            empty = True
            print(f"{path}: ingen text att mäta")
            continue
        print(f"{path}: {n} ord, {len(raw.strip())} tecken, {len(sents)} meningar, "
              f"medel {n / len(sents):.1f}, max {max(lens)} ord/mening")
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
                if len(split_sentences(MARKUP.sub("", line, count=1))) > 1:
                    bad.append((i, line.strip()))
            if bad:
                print(f"  {len(bad)} rader med mer än en mening:")
                for i, line in bad:
                    print(f"    rad {i}: {line}")
            else:
                print("  högst en mening per rad")

    if len(counts) > 1:
        if counts[0] and counts[-1]:
            change = (counts[-1] - counts[0]) / counts[0] * 100
            print(f"ändring: {counts[0]} -> {counts[-1]} ord ({change:+.1f} %)")
        else:
            print("ändring: går inte att räkna ut, en av filerna saknar text")
    sys.exit(1 if empty else 0)


if __name__ == "__main__":
    main()
