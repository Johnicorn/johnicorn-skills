---
name: sesijas-nodosana
description: Sesijas beigu nodošana (handoff) projektā, ko var turpināt cits aģents citā rīkā (Claude Code ↔ Antigravity). Ieraksta mācības, aizstāj HANDOFF.md ar vienu jaunu bloku, pārnes atvērtos punktus, atjauno session-log no git, palaiž handoff sargu un komitē. Lieto katras sesijas beigās un pirms rīka maiņas, kad cilvēks saka "nodod", "beidzam", "handoff", "uzraksti HANDOFF", "pārslēdzos uz Antigravity/Claude", "wrap up", vai kad saruna kļuvusi gara.
---

# Sesijas nodošana

Nākamais lasītājs var būt cits modelis citā rīkā, kurš neredz šo sarunu. Viņam ir tikai repo faili
un git. Raksti tā, lai viņš var turpināt, neko neminot.

## Soļi

1. **Apstājies.** Pabeidz vai apstādini tekošo soli; jaunu nesāc. Pabeigtu darbu komitē kā fāzi.
2. **Savāc faktus** (ne no atmiņas):
   - sesijas sākums: `git log -1 --format=%h -- HANDOFF.md` (pēdējais commit, kas mainīja HANDOFF);
   - `git status --short`, `git log --oneline <sākums>..HEAD`, `git diff --stat <sākums>`;
   - ja HANDOFF sacīs, ka testi vai pārbaude iziet, palaid tos **tagad**, pēc pēdējās izmaiņas.
3. **Mācības.** Ja sesijā radās mācība, ieraksti to ar skillu `macibu-cilpa` (režīms "ierakstīt") un
   atceries faila nosaukumu HANDOFF rindai **MĀCĪBAS**. Ja mācības nav, rindā raksti "nav".
4. **Ilgstoši fakti.** Fakts vai cilvēka lēmums, kas būs vajadzīgs vēl pēc vairākām sesijām →
   `atmina/` ar izcelsmi `[datums · avots]`. Tikai apstiprināts vai pārbaudīts; minējums tur nenonāk.
5. **Plāns.** Ja cilvēks šajā sesijā apstiprināja plānu, tam jābūt failā `docs/plani/`.
6. **Izlasi veco bloku** un izraksti punktus, kas joprojām ir atvērti. Tie jāpārnes, citādi tie pazūd.
7. **Aizstāj bloku.** Pārraksti `HANDOFF.md` pēc šablona. Failā paliek tieši viens `## ` virsraksts.
   Vēsturi nepievieno.
   - **Sesija sākās no:** 2. solī atrastais hash.
   - **Izdarīts un pārbaudīts:** tikai tas, kas izdarīts un pārbaudīts, ar pārbaudi (komanda → rezultāts).
   - **Nav pabeigts vai nav pārbaudīts:** viss pārējais. Nepārbaudītu uzvedību raksti kā nodomu vai
     minējumu, ne kā faktu.
   - **Lēmumi un fakti:** kas izlēma, kad, īss citāts.
   - **Atvērts vai bloķēts:** precīza komanda un kas to atteica (ne "X nestrādā").
   - **NĀKAMAIS:** numurēti, pārbaudāmi soļi. **NĀKAMĀ VIDE:** kurš rīks un kāpēc.
     **PĀRBAUDE:** "nav veikta", ja šī sesija mainīja kodu un neviens cits to vēl nav pārbaudījis.
     **MĀCĪBAS:** vault faila nosaukums vai "nav".
   - Datumus ņem no `git log` vai `date`, ne no galvas. Nekādu atslēgu, paroļu, tokenu.
8. **Session-log.** Palaid `git log --format="| %ad | %h | %s |" --date=short -- HANDOFF.md` un ar tās
   izvadi aizstāj `docs/session-log.md` tabulas rindas (zem galvenes; jaunākā augšā).
   Žurnālā ir **aizstātie** bloki; šīs sesijas bloks tajā parādīsies, kad nākamā sesija to aizstās.
9. **Sargs.** `python tools/handoff_guard.py HANDOFF.md --field-regex "NĀKAMAIS"` (Windows, ja `python`
   neatbild: `py`). Ja krīt, labo HANDOFF, ne sargu. Ja Python nav: pārbaudi ar roku — tieši viens
   `## ` virsraksts, ≤150 rindas, rinda `NĀKAMAIS` ir, `ARCHIVE SENTINEL` ir pēdējā rinda.
10. **Commit.** `git status` — pievieno tikai savus failus (`git add <faili>`, ne `git add -A`, ja
    redzi svešus). Pārbaudi, ka nav atslēgu failu. Ziņa: `handoff: <tēma>`. Push tikai pēc lūguma.
11. **Pasaki cilvēkam** 3 rindās: kas izdarīts, kas nākamais un kurā rīkā, un frāzi nākamajai sesijai:
    "Lasi HANDOFF.md un dari NĀKAMAIS (1)."

**Pabeigts, kad:** sargs saka OK, commit ir izdarīts, `git status` ir tīrs (vai cilvēkam nosaukts,
kas palika nekomitēts un kāpēc).
