# Sálmaskrá

Leiðbeiningar um uppsetningu prentaðrar sálmaskrár, ásamt HTML-sniðmátum sem hægt er að fylla út og nota sem prentpróf. Prentsmiðjan staðfestir endanlega pappírsstærð, brot, skurð og lit.

## Brot og útlitsafbrigði

**A4-þríbrot** er algengasta form sálmaskrár á Íslandi, og er það **mælt með sem sjálfgefið** hér. Eitt A4-blað í langformi (297 × 210 mm) er brotið tvisvar, þannig að sex dálkar verða til: þrír utan og þrír innan. Þetta er bréfa- eða rúllubrot (letter/roll fold, C-brot).

Utan, frá vinstri til hægri:

1. Innri flipi, aðeins mjórri (**97 mm**), svo hann renni inn án þess að kreppast
2. Baksíða (**100 mm**)
3. Forsíða (**100 mm**), hægra megin

Innan, frá vinstri til hægri (eftir tvíhliða prentun með snúningi um stuttu brúnina): forsíðan að innan (**100 mm**), miðdálkur (**100 mm**), og innri flipi að innan (**97 mm**). Samanlagt 297 mm.

**Önnur brot**, ef fjölskyldan vill annað:

- **A4 brotið í A5.** Blaðinu er brotið einu sinni í miðju. Þrjú útlitsafbrigði: klassískt (með krossi), lágstemmt, og myndaríkt.
- **Eldri prófstærðir í punktum** (tvíbrot og þríbrot án millimetramála). Ætlaðar sem stór prentpróf, ekki sem endanleg pappírsstærð.

Tákn, til dæmis kross, má fella út eða skipta út eftir trú og aðstæðum.

## Prentun og brot á A4-þríbroti

1. Opnaðu `salmaskra/src/a4-thribrot.html` í vafra. Þar eru utan- og innsíða í einu skjali, tilbúin í eina PDF-skrá með tveimur síðum. (Sérskjöl, `a4-thribrot-utan.html` og `a4-thribrot-innan.html`, duga líka til yfirferðar.)
2. Prentaðu á A4, **langform** (landscape), **án spássía**.
3. Við tvíhliða prentun skaltu snúa blaðinu um **stuttu brúnina** (short-edge flip). Í prentvalmyndum heitir þetta oft „stutt brún“, „Short Edge“ eða „Flip on short edge“. Ef snúið er um löngu brúnina lendir innsíðan á hvolfi.
4. Eftir prentun, með innsíðuna upp (forsíðan niður):
   - Fyrst er **hægri** dálkurinn (97 mm, innri flipinn) brotinn inn á miðjuna.
   - Síðan er **vinstri** dálkurinn (forsíðan að innan, 100 mm) brotinn yfir.
5. Lokað eintak sýnir þá forsíðuna framan á, og baksíðuna aftan á. Flipinn liggur innan.

Á sniðmátinu eru stutt brotsmerki efst og neðst á brotlínunum. Þau má fela með því að setja `.brotsmerki { display: none; }` í stílsniðið, eða fella merkin út úr HTML-skránni, áður en endanlegt eintak er prentað. Biddu prentsmiðjuna um að staðfesta skurð, spássíur og brot.

Merkið „DRÖG“ er á sniðmátinu þar til fjölskyldan samþykkir endanlega útgáfu. Þá er merkið fellt út.

## Hvað er á skránni

**Forsíða**

- Tákn, ef það á við
- Forsíðumynd, eftir útliti (sporöskjulaga rammi, heil síða, eða engin)
- Fullt nafn
- Fæðingar- og andlátsdagur
- Staður, dagur og tími útfararinnar

**Innsíða**

- Dagskrá athafnarinnar í þremur dálkum: forspil, bænir, sálmar og lög, ritningarlestrar, guðspjall, minningarorð, moldun, blessun og eftirspil
- Nöfn prests eða athafnarstjóra, organista og annarra flytjenda
- Hægt er að bæta við ljósmynd í miðdálk eða flipa, en sjálfgefið er dagskráin ein

**Baksíða og innri flipi**

- Fleiri myndir, ef fjölskyldan vill
- Þakkir, og upplýsingar um erfidrykkju eða jarðsetningu

## Myndir

Í þessu sniðmáti eru aðeins hlutlausir myndarammar, ekki fjölskyldumyndir. Skiptu þeim út fyrir eigin myndir þegar þær hafa verið valdar. Vistaðu raunverulegar myndir utan git, til dæmis í `einkagogn/`.

Hafðu prentgæði í huga: skannaðu eða notaðu frumrit fremur en myndir teknar af innrömmudu veggmyndinni, og skoðaðu upplausn áður en prentað er. Prentsmiðjan getur sagt til um lágmarksstærð og litasnið.

**Fjöldi mynda.** Á innri flipa A4-þríbrotsins, og í öðrum myndadálkum (til dæmis baksíðu og innsíðu A5-myndaríka útlitsins), raðast myndirnar sjálfkrafa eftir fjölda. Bættu við eða eyddu `<figure>`-einingum í HTML-skránni: ein mynd fyllir dálkinn, tvær til þrjár raðast lóðrétt, fjórar mynda 2 × 2, fimm fá eina breiða efst og svo 2 × 2, og sex eða fleiri fléttast í tvær dálkar. Hlutfall hverrar myndar helst með `object-fit: cover`. Sjálfgefið sýnir flipinn þrjár myndir. Athugasemdir í HTML-sniðmátinu sýna hvernig á að bæta við eða fjarlægja myndir. Ef ein mynd á að vera aðeins stærri er hægt að setja `class="stor"` á `<figure>`. Sýnishorn af flipa með einni og fimm myndum er í `prentprof/a4-thribrot-utan-1-og-5-myndir.png`.

## HTML-sniðmátin

Skrárnar eru í `salmaskra/src/`. Staðgengilsmyndir eru í `salmaskra/myndir/`.

**A4-þríbrot (mælt með)**

- `a4-thribrot.html` með `a4-thribrot.css` — utan og innan í einu skjali, til tvíhliða prentunar
- `a4-thribrot-utan.html` og `a4-thribrot-innan.html` — sömu dálkar, hvor síða í sínu skjali
- A4 í langformi, dálkar 97 mm + 100 mm + 100 mm

**A4 → A5 (prentun á A4 í langformi, brotið einu sinni)**

- `a5-klassiskt-utan.html` og `a5-klassiskt-innan.html` með `a5-klassiskt.css`
- `a5-minimal-utan.html` og `a5-minimal-innan.html` með `a5-minimal.css`
- `a5-myndarikt-utan.html` og `a5-myndarikt-innan.html` með `a5-myndarikt.css`

**Eldri prófstærðir í punktum**

- `tri-utan.html` og `tri-innan.html` með `tri.css` — þríbrot, 3000 × 2121 px
- `tvi-utan.html` og `tvi-innan.html` með `tvi.css` — tvíbrot, 2400 × 1697 px
