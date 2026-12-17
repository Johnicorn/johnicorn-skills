---
name: sesijas-sakums
description: Sesijas sākuma rituāls projektā, kurā pārmaiņus strādā vairāki aģenti (Claude Code, Antigravity). Izlasa HANDOFF.md un atmiņu, pārbauda git stāvokli, atrod nekomitētu vai neaprakstītu cita aģenta darbu un vienā īsā ziņā pasaka, kur esam un kas nākamais. Lieto sesijas pašā sākumā, kad cilvēks saka "turpini", "lasi HANDOFF", "kur palikām", "sāc sesiju", "continue where we left off", vai kad projekts atvērts no cita rīka.
---

# Sesijas sākums

Iepriekšējo sesiju varēja vadīt cits aģents citā rīkā. Tavs uzdevums ir saprast stāvokli no
failiem un git, ne no pieņēmumiem, un pateikt cilvēkam, ja kaut kas nesakrīt.

**Sesijas sākums** ir pēdējais commit, kas mainīja `HANDOFF.md`:
`git log -1 --format=%h -- HANDOFF.md`. To nevajag atcerēties: beigās to var izrēķināt vēlreiz.

## Soļi

1. **Lasi.** `AGENTS.md` (ja vēl nav ielādēts), `HANDOFF.md`, `atmina/00-indekss.md` un no tā tos
   failus, kas attiecas uz šīs sesijas uzdevumu. Ja HANDOFF norāda plāna failu, izlasi to.
2. **Git.** Palaid `git status --short`, `git log --oneline -10` un `git log -1 --format=%h -- HANDOFF.md`.
3. **Salīdzini.**
   - Nekomitētas izmaiņas, ko HANDOFF neapraksta: **apstājies un jautā**. Tas var būt cita aģenta
     nepabeigts darbs vai aizmirsts commit. Nekomitē, neatcel un nepārraksti tās bez cilvēka ziņas.
   - Commiti pēc sesijas sākuma commit (`git log --oneline <sākums>..HEAD`): kāds strādāja bez
     nodošanas. Pasaki to un parādi šos commitus.
   - HANDOFF rindā **NĀKAMĀ VIDE** minēts cits rīks: pasaki to (cilvēks to var mainīt apzināti).
   - **PĀRBAUDE: nav veikta**, un iepriekšējā sesija mainīja kodu: iesaki krusta pārbaudi
     (skills `krusta-parbaude`) pirms jauna darba.
   - Ja nav `HANDOFF.md`: iesaki skillu `stafetes-iestatisana`.
4. **Ziņo cilvēkam** ne vairāk kā 5 rindās:
   - kur esam (viens teikums no HANDOFF, ar datumu un rīku, kas to rakstīja);
   - nākamais solis (no **NĀKAMAIS**);
   - kas nesakrīt (vai "viss sakrīt");
   - tavs ieteikums, ar ko sākt.
5. **Tad plāns.** Kad cilvēks nosauc uzdevumu (vai apstiprina NĀKAMAIS), pirmā atbilde ir plāns ar
   kritēriju "pabeigts, kad". Apstiprinātu plānu ieraksti `docs/plani/`, jo čats nav glabātuve.

## Ko nedarīt
- HANDOFF un atmiņa ir otrreizēji avoti. Ja tie runā pretī kodam vai git, tici kodam un pasaki to.
- Nesāc darbu, kamēr nav atrisinātas svešas nekomitētas izmaiņas.
- Nelabo HANDOFF sesijas sākumā. To aizstāj sesijas beigās (skills `sesijas-nodosana`).
