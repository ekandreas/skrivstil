# skrivstil

skrivstil skriver om en text som du redan har. Du väljer en skrivstil eller en språkstandard, och texten skrivs om efter den. Texten behåller sitt språk. Fakta, siffror och namn finns kvar.

skrivstil är en skill, alltså ett paket med instruktioner som en AI-agent kan läsa in. Den följer formatet [Agent Skills](https://agentskills.io).

*An agent skill that rewrites a text you already have. You pick a writing style or a language standard, such as plain language, Easy-to-Read, CEFR or STE100. It works with Claude Code, Codex and other tools that read `SKILL.md`. The instructions are in Swedish, but the skill works on text in any language.*

## Så använder du den

Skriv som vanligt till din agent. Skillen startar av sig själv:

- "Skriv om det här mejlet mer formellt"
- "Förkorta texten till hälften"
- "Gör om det här till klarspråk"
- "Skriv en lättläst version av villkoren"

Du kan också starta den själv. I Claude Code skriver du:

```
/skrivstil förkorta <text eller sökväg till fil>
```

I andra verktyg räcker det att nämna den: "använd skrivstil, läge förkorta".

Väljer du inget läge används `standard`.

## Stilar

| Läge | Gör |
|---|---|
| `standard` | Byter ord och formuleringar. Innebörd, ton och längd är kvar |
| `flytande` | Tar bort det som är klumpigt eller upprepas. Binder ihop meningarna |
| `formell` | Gör texten mer formell: ingen slang, exakt och artig |
| `akademisk` | Saklig och opersonlig ton med försiktiga påståenden |
| `enkel` | Vardagliga ord och korta meningar som en läsare på 11–14 år kan följa |
| `kreativ` | Tydliga bilder, starka verb och varierad rytm |
| `förkorta` | 30–50 % färre ord. Alla viktiga punkter är kvar |
| `utöka` | 30–60 % fler ord genom förklaringar. Inga nya fakta |

## Standarder

| Läge | Bygger på | Språk |
|---|---|---|
| `klarspråk` | ISO 24495-1 Plain language | Alla |
| `lättläst` | Inclusion Europe "Information for all" och ISO/IEC 23859 | Alla |
| `cefr` | Nivå A2–B1 i Europarådets skala för språkkunskap | Alla |
| `cdc` | CDC Clear Communication Index | Alla |
| `ux` | Vanliga regler för text i appar och på webbsidor | Alla |
| `amazon` | PM i löpande text, som Amazon skriver dem | Alla |
| `ste100` | ASD-STE100 Simplified Technical English | Engelska |
| `ace` | Attempto Controlled English | Engelska |
| `oxford3000` | Oxford 3000 | Engelska |
| `basic-english` | Ogdens Basic English | Engelska |
| `globish` | Globish och VOA Learning English | Engelska |
| `awl` | Academic Word List | Engelska |

Sex av standarderna finns bara för engelska. De bygger på engelska ordlistor eller engelsk grammatik. Är din text på ett annat språk översätter skillen den inte. Den använder de regler som fungerar på alla språk, till exempel korta meningar och aktiv form. Aktiv form betyder att det står vem som gör vad. Sedan talar skillen om vad den gjorde.

## Begränsningar

- **Skillen följer grundtankarna i standarderna. Den lovar inte att en text klarar deras krav.** Reglerna i `references/standarder.md` är skillens egen beskrivning. De är inte standardernas egna texter. ISO-standarderna kostar pengar att läsa. STE100 har en ordbok med godkända ord, och utan den går en text inte att kontrollera.
- Gränserna för meningslängd i `cefr` är skillens egna. CEFR beskriver hur väl en person kan ett språk. Den säger inte hur en text ska skrivas.
- ISO/IEC 23859 gäller text i appar och andra gränssnitt. Läget `lättläst` bygger mest på Inclusion Europes regler, och här används det på alla slags texter.
- En lättläst text ska testas med de tänkta läsarna innan du kallar den lättläst.
- I lägena `oxford3000`, `basic-english`, `globish` och `awl` utgår modellen från vad den själv kan om ordlistorna. Listorna följer inte med, så ingen kontrollerar varje ord mot dem.
- Skillen är gjord för vanlig text, inte för kod.

## Det här behöver du

- Ett verktyg som kan läsa Agent Skills. Du kan också använda vilken modell som helst och klistra in instruktionerna själv (se nedan).
- Python 3 för mätskriptet. Inga extra paket behövs.

## Installera

Skillen är en mapp med filen `SKILL.md`. Instruktionerna fungerar med olika modeller. Kopiera mappen med `git clone` till den plats där ditt verktyg letar efter skills. Mappen ska heta `skrivstil`.

Claude Code:

```bash
git clone https://github.com/ekandreas/skrivstil ~/.claude/skills/skrivstil
```

OpenAI Codex:

```bash
git clone https://github.com/ekandreas/skrivstil ~/.codex/skills/skrivstil
```

Andra verktyg som kan läsa Agent Skills: se i verktygets dokumentation var skills ska ligga, och kopiera mappen dit. Starta en ny session efteråt.

### Om ditt verktyg inte kan läsa skills

Instruktionerna är vanlig text. Gör så här:

1. Kopiera innehållet i `SKILL.md`.
2. Kopiera avsnittet för ditt läge ur `references/stilar.md` eller `references/standarder.md`.
3. Klistra in båda som systemprompt, alltså den instruktion modellen får innan samtalet börjar. Du kan också klistra in dem först i samtalet.
4. Klistra in texten som du vill skriva om.

Kan modellen inte köra mätskriptet? Kör det själv på resultatet.

## Mätskriptet

Vissa lägen har mål som går att mäta, till exempel hur lång texten får bli. Skillen gissar inte. Den mäter med `scripts/textstat.py`. Du kan också köra skriptet själv:

```bash
python3 scripts/textstat.py original.txt omskriven.txt
```

```
original.txt: 139 ord, 866 tecken, 5 meningar, medel 27.8, max 53 ord/mening
omskriven.txt: 71 ord, 467 tecken, 9 meningar, medel 7.9, max 12 ord/mening
ändring: 139 -> 71 ord (-48.9 %)
```

- `--max N` visar de meningar som är längre än N ord.
- `--lines` visar de rader som har mer än en mening. Det används för lättläst.
- `-` som filnamn läser en fil från stdin, alltså text som skickas in från ett annat kommando.
- Skriptet räknar inte kodblock, kod inne i en mening eller länkadresser.
- Skriptet delar texten i meningar efter enkla regler. Det kan ta fel vid förkortningar.
- Skriptet är gjort för språk som har blanksteg mellan orden.

## Innehåll

```
SKILL.md                   lägesval, gemensamma regler, mätning, leverans
references/stilar.md       regler för de åtta stilarna
references/standarder.md   regler för de tolv standarderna
scripts/textstat.py        ord- och meningsräknare
```

## Vem har gjort den?

skrivstil är gjord av Andreas Ek på [Elseif AB](https://elseif.se).

## Licens

skrivstil har MIT-licens. Det betyder att du får:

- använda den fritt
- ändra den
- kopiera den och sprida den vidare
- använda den kommersiellt, alltså för att tjäna pengar

Det finns ett enda krav. När du sprider skillen vidare ska licenstexten följa med. Det ska också raden om vem som har upphovsrätten. Hela texten finns i [LICENSE](LICENSE).
