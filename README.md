# skrivstil

En skill för [Claude Code](https://docs.claude.com/en/docs/claude-code) som skriver om en text du redan har, i en vald skrivstil eller enligt en språkstandard. Texten behåller sitt språk, och fakta, siffror och namn finns kvar.

*A Claude Code skill that rewrites existing text in a chosen writing style or according to a language standard (plain language, Easy-to-Read, CEFR, STE100 and others). The instructions are written in Swedish; the skill works on text in any language.*

## Så använder du den

Skriv som vanligt till Claude. Skillen startar av sig själv:

- "Skriv om det här mejlet mer formellt"
- "Förkorta texten till hälften"
- "Gör om det här till klarspråk"
- "Skriv en lättläst version av villkoren"

Du kan också anropa den direkt:

```
/skrivstil förkorta <text eller sökväg till fil>
```

Anger du inget läge används `standard`.

## Stilar

| Läge | Gör |
|---|---|
| `standard` | Nya ord och formuleringar, samma innebörd, ton och längd |
| `flytande` | Tar bort klumpighet och upprepning, lägger till naturliga övergångar |
| `formell` | Höjer registret, ingen slang, precist och artigt |
| `akademisk` | Opersonlig, saklig ton med försiktiga påståenden |
| `enkel` | Vardagliga ord och korta meningar, läsbart för 11–14 år |
| `kreativ` | Konkreta bilder, starka verb, varierad rytm |
| `förkorta` | 30–50 % färre ord, alla viktiga punkter kvar |
| `utöka` | 30–60 % fler ord genom förtydliganden, inga nya fakta |

## Standarder

| Läge | Bygger på | Språk |
|---|---|---|
| `klarspråk` | ISO 24495-1 Plain language | Alla |
| `lättläst` | ISO/IEC 23859 och Inclusion Europe "Information for all" | Alla |
| `cefr` | Europarådets referensram, nivå A2–B1 | Alla |
| `cdc` | CDC Clear Communication Index | Alla |
| `ux` | Praxis för gränssnittstext | Alla |
| `amazon` | Narrativt PM i Amazon-stil | Alla |
| `ste100` | ASD-STE100 Simplified Technical English | Engelska |
| `ace` | Attempto Controlled English | Engelska |
| `oxford3000` | Oxford 3000 | Engelska |
| `basic-english` | Ogdens Basic English | Engelska |
| `globish` | Globish och VOA Learning English | Engelska |
| `awl` | Academic Word List | Engelska |

Standarderna som bara finns för engelska bygger på engelska ordlistor eller engelsk grammatik. Är texten på ett annat språk översätter skillen inte. Den använder det som går att föra över, till exempel meningslängd och aktiv form, och säger vad den gjorde.

## Begränsningar

- **Skillen följer principerna i standarderna. Den intygar inte att en text uppfyller dem.** Reglerna i `references/standarder.md` är en arbetsbeskrivning och inte standardtexterna. ISO-standarderna är inte fritt tillgängliga, och STE100 kräver sin kontrollerade ordbok för att kunna verifieras.
- Lättläst text ska testas med målgruppen innan den publiceras under den beteckningen.
- Ordlistelägena (`oxford3000`, `basic-english`, `globish`, `awl`) bygger på modellens kunskap om listorna. Listorna följer inte med, så ordvalet kontrolleras inte ord för ord.
- Skillen är till för löpande text, inte kod.

## Krav

- Claude Code
- Python 3 för mätskriptet (inga paket utöver standardbiblioteket)

## Installera

```bash
git clone https://github.com/ekandreas/skrivstil ~/.claude/skills/skrivstil
```

Starta sedan en ny session i Claude Code. Mappnamnet `skrivstil` blir skillens namn, och `SKILL.md` hänvisar till mätskriptet på just den sökvägen.

## Mätskriptet

Lägen med mätbara mål kontrolleras med `scripts/textstat.py` i stället för att uppskattas. Skriptet går också att köra för sig:

```bash
python3 scripts/textstat.py original.txt omskriven.txt
```

```
original.txt: 139 ord, 866 tecken, 5 meningar, medel 27.8, max 53 ord/mening
omskriven.txt: 71 ord, 467 tecken, 9 meningar, medel 7.9, max 12 ord/mening
ändring: 139 -> 71 ord (-49 %)
```

- `--max N` listar meningar som är längre än N ord.
- `--lines` listar rader som innehåller mer än en mening (för lättläst).
- `-` som filnamn läser från stdin.

## Innehåll

```
SKILL.md                   lägesval, gemensamma regler, mätning, leverans
references/stilar.md       regler för de åtta stilarna
references/standarder.md   regler för de tolv standarderna
scripts/textstat.py        ord- och meningsräknare
```

## Licens

MIT, se [LICENSE](LICENSE).
