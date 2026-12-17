---
name: macibu-cilpa
description: Mācību cilpa caur Obsidian vault — sesijā radušos mācību ieraksta kā melnrakstu vault iesūtnē (vai kā pierādījuma rindu esošam likumam), un atsevišķā vault sesijā kopā ar cilvēku tās ratificē par likumiem, kas atgriežas aģentu noteikumos. Trīs režīmi — "iestatīt vault", "ierakstīt", "ratificēt". Lieto sesijas beigās, kad radās kļūda, labojums vai pārsteigums, un kad cilvēks saka "ieraksti mācību", "lesson learned", "ratificē mācības", "iestati mācību vault".
---

# Mācību cilpa

Kļūda, kas netiek pierakstīta, atkārtojas nākamajā sesijā, arī citā rīkā. Cilpa ir: sesija →
melnraksts → cilvēka ratifikācija → likums → noteikumi, ko lasa visi aģenti. Aģents mācības
**ieraksta**; likumus **apstiprina tikai cilvēks**.

Vault ceļš ir globālajos noteikumos (rinda "Mācību vault"). Ja tā nav, pajautā cilvēkam vienreiz
un iesaki to ierakstīt `~/.gemini/AGENTS.md`. Vault ir parasta mape ar markdown failiem, ko atver
Obsidian; aģents raksta failus tieši.

## Režīms "iestatīt vault"

Izveido (ja nav) un `git init` vault mapē:

```
<vault>/
  inbox/              melnraksti (status: draft) un _pieradijumi.md
  macibas/            apstrādātās mācības (status: ratificēta | noraidīta)
  likumi/             ratificēti likumi, viena lapa katrai tēmai
  _likumi.md          rādītājs: viena rinda katram likumam, ne vairāk kā 20
```

Šabloni ir šī skilla mapē `templates/`: `_likumi.md` → vault saknē, `_pieradijumi.md` → `inbox/`.
Tukšajās mapēs `macibas/` un `likumi/` ieliec tukšu `.gitkeep`, citādi git tās nesaglabā.
Commit: `vault: iestatīšana`. Pasaki cilvēkam: Obsidian → "Open folder as vault" → šī mape.

## Režīms "ierakstīt" (sesijas beigās vai uzreiz pēc notikuma)

1. **Vai tā ir mācība?** Jā, ja: kļūda maksāja laiku; cilvēks tevi laboja; rīks uzvedās citādi,
   nekā gaidīji; kaut kas nostrādāja un būtu jāatkārto. Ja nekā tāda nebija, neraksti neko.
2. **Vai tas jau ir likums?** Izlasi `<vault>/_likumi.md` un pameklē `<vault>/likumi/`. Ja tas ir
   esoša likuma punkta gadījums, **neraksti jaunu failu**: pievieno vienu rindu
   `<vault>/inbox/_pieradijumi.md`:
   `| GGGG-MM-DD | [[likuma-lapa]] · <punkta virsraksts> | <projekts> | <fakts vienā teikumā> | <avots> |`
3. **Citādi — melnraksts** `<vault>/inbox/GGGG-MM-DD-<īss-nosaukums>.md` pēc `templates/melnraksts.md`.
   Ja der esoša likuma lapa, bet punkta tajā nav, frontmatter ieliec `likums_kandidats: <lapa>`.
4. **Saturs ir metode, ne noslēpumi.** Bez atslēgām, paroļu, klientu personas datiem.
5. Vault commit: `macibas: <īss nosaukums>`.

## Režīms "ratificēt" (atsevišķa sesija vault mapē, kad cilvēks to prasa)

1. Izlasi visus `inbox/*.md` ar `status: draft` un `inbox/_pieradijumi.md`.
2. Sagrupē pēc tēmas. Katrai grupai piedāvā vienu no trim, ar pamatojumu:
   - **jauns likums** (vienā teikumā + kāpēc tas ir vajadzīgs, ko maksāja tā trūkums);
   - **papildināt esošu likumu** (kuru lapu, kuru punktu);
   - **noraidīt** (iemesls: vienreizējs gadījums, jau ietverts, nav pārbaudāms).
3. Cilvēks izlemj katru grupu. Bez viņa vārda neko neratificē.
4. Apstiprinātais:
   - likuma lapa `likumi/<tēma>.md` pēc `templates/likums.md` (vai jauns punkts esošā lapā);
   - viena rinda `_likumi.md` (ja rindu būtu vairāk par 20, piedāvā apvienot);
   - melnraksti → `macibas/` ar `status: ratificēta` un saiti uz likumu;
   - pierādījumu rindas → zem attiecīgā punkta likuma lapā; no `_pieradijumi.md` tās izņem.
5. Noraidītais → `macibas/` ar `status: noraidīta` un `iemesls:`.
6. **Atpakaļ noteikumos.** Ja likums jāzina katrā sesijā, piedāvā vienu rindu globālajos noteikumos
   (`~/.gemini/AGENTS.md`) vai projekta `AGENTS.md`. Globālo failu maini tikai ar cilvēka OK.
7. Vault commit: `ratifikācija: <datums>`. Pasaki cilvēkam: cik ratificēts, papildināts, noraidīts.

**Pabeigts, kad:** iesūtnē nav melnrakstu bez lēmuma, `_likumi.md` ≤ 20 rindas, viss komitēts.
