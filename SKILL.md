---
name: skrivstil
description: Skriver om en befintlig löpande text (inte kod) i en vald skrivstil (standard, flytande, formell, akademisk, enkel, kreativ, förkorta, utöka) eller enligt en språkstandard (klarspråk ISO 24495-1, lättläst/Easy-to-Read, CEFR A2–B1, CDC Clear Communication Index, ASD-STE100, Attempto Controlled English, UX-writing, Amazon-narrativ, Oxford 3000, Basic English, Globish/VOA, Academic Word List). Använd när användaren vill skriva om, omformulera, parafrasera, förenkla, förkorta, förlänga, göra mer formell eller anpassa en text till klarspråk eller lättläst. Triggers - "skriv om", "omformulera", "gör den här texten enklare/kortare/längre/mer formell", "klarspråk", "lättläst", "rewrite", "paraphrase", "plain language", "simplify", "shorten", "expand".
---

# Skrivstil

Skriver om en text som användaren redan har. Ett läge per körning: antingen en
**stil** eller en **standard**. Skillen är till för omskrivning, inte för att
författa ny text från noll.

## Arbetsgång

1. **Hitta texten.** Inklistrad text, en fil eller en URL. Saknas text: be om den.
2. **Välj läge.** Använd det läge användaren namnger. Beskriver de bara ett mål
   ("så att en tolvåring förstår", "max 280 tecken", "till en myndighet"),
   välj det läge i tabellerna nedan som passar och säg vilket du valde. Sägs
   ingenting: `standard`.
3. **Läs lägets regler.** Stilar finns i `references/stilar.md`, standarder i
   `references/standarder.md`. Läs bara avsnittet för det valda läget.
4. **Skriv om.**
5. **Mät** om läget har mätbara mål (se nedan) och rätta det som missar.
6. **Leverera** enligt avsnittet Leverans.

## Regler som gäller alla lägen

- **Samma språk som originalet.** Översätt aldrig om användaren inte ber om det.
- **Innehållet består.** Fakta, siffror, namn, datum, citat och förbehåll ska
  finnas kvar och betyda samma sak. Lägg aldrig till nya fakta, inte heller i
  `utöka`.
- **Citat, kod, produktnamn och facktermer** lämnas orörda. En standard kan
  kräva att en term förklaras, men termen byts inte ut mot något vagare.
- **Formatet består** (rubriker, listor, länkar, styckeindelning, markdown) om
  inte läget kräver något annat. Lättläst börjar varje mening på ny rad, och
  lägen med regeln ett ämne per stycke får dela ett långt stycke.
- **Ändra bara det läget kräver.** `formell` ska inte också korta texten;
  `förkorta` ska inte också byta ton.
- Är något i originalet tvetydigt eller ser fel ut: skriv om det troget och
  nämn saken på en rad efter texten. Rätta inte sakinnehåll i tysthet.

## Stilar

| Läge | Gör | Passar |
|---|---|---|
| `standard` | Nya ord och formuleringar, samma innebörd, ton och längd | Vardaglig omformulering |
| `flytande` | Tar bort klumpighet och upprepning, lägger till naturliga övergångar | Råa utkast, text av någon som inte har språket som modersmål |
| `formell` | Höjer registret, ingen slang, precist och artigt | Affärsbrev, rapporter, officiella förfrågningar |
| `akademisk` | Opersonlig, saklig ton med försiktiga påståenden | Uppsatser, avhandlingar, forskningssammanfattningar |
| `enkel` | Vardagliga ord och korta meningar, läsbart för 11–14 år | Breda målgrupper, instruktioner, webbtexter |
| `kreativ` | Konkreta bilder, starka verb, varierad rytm, alla fakta kvar | Blogg, sociala medier, berättande |
| `förkorta` | 30–50 % färre ord, alla viktiga punkter kvar | Sammanfattningar, teckengränser |
| `utöka` | 30–60 % fler ord genom förtydliganden, inga nya fakta | Tunna utkast, ordkrav |

## Standarder

| Läge | Kärna | Språk |
|---|---|---|
| `klarspråk` | ISO 24495-1: läsaren ska hitta, förstå och kunna använda informationen | Alla |
| `lättläst` | Inclusion Europe och ISO/IEC 23859: en idé per mening, en mening per rad | Alla |
| `cefr` | Läsbart på nivå A2–B1: högfrekventa ord, korta meningar, inga idiom | Alla |
| `cdc` | CDC Clear Communication Index: huvudbudskap först, tydlig uppmaning, siffror förklarade | Alla |
| `ux` | Gränssnittstext: kort, nyckelordet först, "du", säg vad som händer sedan | Alla |
| `amazon` | Narrativt PM: slutsatsen först, hela stycken, data i stället för adjektiv | Alla |
| `ste100` | ASD-STE100: instruktioner högst 20 ord, beskrivningar högst 25, imperativ och aktiv form | Engelska |
| `ace` | Attempto Controlled English: varje mening ett faktum eller en regel, entydig | Engelska |
| `oxford3000` | Bara ord från Oxford 3000, de cirka 3000 viktigaste orden att lära sig | Engelska |
| `basic-english` | Ogdens Basic English, 850 ord | Engelska |
| `globish` | Globish och VOA Learning English, cirka 1500 ord | Engelska |
| `awl` | Akademiskt ordförråd från Academic Word List | Engelska |

### Standarder som bara finns för engelska

`ste100`, `ace`, `oxford3000`, `basic-english`, `globish` och `awl` bygger på
engelska ordlistor eller engelsk grammatik. Är texten inte på engelska:
översätt inte. Gör så här i stället, och säg på en rad vad du gjorde:

- **`ste100` och `ace`:** använd de regler i lägets avsnitt som inte hänger på
  engelsk grammatik eller på ordboken. Dit hör meningslängd, en instruktion
  eller ett faktum per mening, aktiv form, imperativ i instruktioner, villkoret
  före instruktionen, ett ämne per stycke och samma term för samma sak. Hoppa
  över regler om engelska tempus, `-ing`-former, artiklar, substantivkluster
  och den kontrollerade ordboken.
- **`oxford3000`, `basic-english` och `globish`:** det finns ingen motsvarande
  ordlista. Använd `enkel` eller `cefr`.
- **`awl`:** använd `akademisk`.

Vill användaren ha äkta STE eller ACE, föreslå att texten först översätts till
engelska.

### Anspråk

Skillen följer **principerna** i standarderna. ISO-texterna är inte fritt
tillgängliga, och STE100 kräver sin kontrollerade ordbok för att kunna
verifieras. Skriv aldrig att en text "uppfyller", "är certifierad enligt" eller
"är godkänd enligt" en standard. Skriv "omskriven enligt principerna i ...".

## Mätning

Uppskatta inte längd och meningslängd. Mät med `scripts/textstat.py`, som
ligger i samma mapp som den här filen. Ange sökvägen dit skillen är
installerad:

```bash
python3 scripts/textstat.py original.txt omskriven.txt --max 20
```

Skriptet visar ord, meningar, medel- och maxlängd per mening för varje fil,
ändringen i procent mellan första och sista filen, och med `--max N` de
meningar som är längre än N ord. Ta bara med `--max` när läget har en gräns
för meningslängd. Med `--lines` listas rader som innehåller mer
än en mening (för `lättläst`). Lägg texterna i en tillfällig katalog, inte i
användarens projekt.

Meningsdelningen är en heuristik som kan ta fel vid förkortningar. Läs de
flaggade meningarna och raderna, och lita inte bara på antalet. Skriptet räknar
inte kodblock, inline-kod och länkadresser. Går skriptet inte att köra (ingen
Python, inget skal): räkna orden själv så noga det går och skriv i leveransen
att siffran är uppskattad.

| Läge | Mål |
|---|---|
| `förkorta` | −30 till −50 % ord (för lite och för mycket är båda miss) |
| `utöka` | +30 till +60 % ord |
| `standard`, `flytande`, `formell` | Längden inom cirka ±10 % |
| `kreativ` | Längden inom cirka ±20 % |
| `enkel` | Medellängd högst cirka 15 ord per mening, `--max 20` |
| `cefr` | Meningar på cirka 8–15 ord, `--max 15` (skillens riktvärde, inte ett CEFR-krav) |
| `lättläst` | En mening per rad, `--max 15 --lines` |
| `amazon` | `--max 30` |
| `globish` | `--max 15` |
| `ste100` | `--max 20`; en flaggad mening som är en beskrivning och inte en instruktion får ha upp till 25 ord |

Lägen som saknas i tabellen har inget längdmål: där får texten bli så lång
eller kort som läget kräver, men inte mer än så.

Missar texten målet: skriv om de meningar som bryter och mät igen. Anger
användaren ett eget mål (antal ord, tecken, procent) gäller det före tabellen.

## Leverans

1. Den omskrivna texten först, utan inledning. Kom texten från en fil och
   användaren bad om att filen ska ändras, ändra filen; annars visa texten.
2. Därefter några korta rader, bara de som behövs: vilket läge som användes om du valde det
   själv, uppmätt längdändring när läget har ett längdmål, och det som inte gick
   att uppfylla (till exempel en mening som inte kan kortas utan att tappa ett
   förbehåll).
3. Ingen lista över varje ändring om användaren inte ber om den.
