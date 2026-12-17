# {{Projekts}} — ieejas punkts aģentiem

{{1–3 teikumi: kas tas ir, kam tas domāts, kā izskatās "gatavs".}}

Šo failu lasa gan Antigravity, gan Claude Code (caur `CLAUDE.md`, kurā ir rinda `@AGENTS.md`).
Viss, kas jāzina abiem aģentiem, dzīvo šī repo failos. Claude atmiņa un Antigravity Knowledge
ir katra rīka privātas, un otrs aģents tās neredz.

<!-- stafete:sakums -->
## Stafete — sesijas sākums un beigas

**Sākumā:** izlasi `HANDOFF.md` un `atmina/00-indekss.md`, palaid `git status` un
`git log --oneline -10`. Ja ir nekomitētas izmaiņas, ko HANDOFF neapraksta, jautā cilvēkam,
pirms turpini: tās var būt cita aģenta nepabeigts darbs. Vienā rindā pasaki, kur esam un kas nākamais.

**Darbā:** pirmā atbilde uzdevumam ir plāns ar kritēriju "pabeigts, kad". Commit pēc katras
pabeigtas fāzes, push tikai pēc lūguma. Vienā mapē vienlaikus strādā tikai viens aģents.

**Beigās (obligāti, jo nākamais var būt cits aģents):**
1. Ja radās mācība, ieraksti to mācību vault iesūtnē.
2. Aizstāj `HANDOFF.md` bloku ar jaunu (nepapildini). Joprojām atvērtos punktus no vecā bloka pārnes.
3. Paveikto raksti tikai pēc darbības un pārbaudes; nepārbaudīto atzīmē kā nepārbaudītu.
4. Atjauno `docs/session-log.md` no git (komanda failā).
5. Palaid `python tools/handoff_guard.py HANDOFF.md --field-regex "NĀKAMAIS"`. Ja krīt, labo HANDOFF, ne sargu.
6. Commit ar ziņu `handoff: <tēma>`.

Skilli (ja uzstādīti): `sesijas-sakums`, `sesijas-nodosana`, `krusta-parbaude`, `macibu-cilpa`.
<!-- stafete:beigas -->

## Projekta noteikumi

- {{noteikums, kas attiecas tikai uz šo projektu}}

## Kur kas atrodas

| Ceļš | Kas tur |
|---|---|
| `HANDOFF.md` | Pašreizējais stāvoklis un nākamais solis |
| `atmina/` | Pārbaudīti fakti un lēmumi, kas der ilgāk par vienu sesiju |
| `docs/plani/` | Apstiprinātie plāni ar "pabeigts, kad" |
| `docs/parbaudes/` | Krusta pārbaužu atskaites |
| `docs/session-log.md` | Sesiju saraksts, ģenerēts no git |
