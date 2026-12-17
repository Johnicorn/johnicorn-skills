---
name: stafetes-iestatisana
description: Iestata "stafeti" — kārtību, kurā Claude Code un Google Antigravity var pārmaiņus strādāt vienā projektā un turpināt viens otra darbu. Divi režīmi — "globāli" (vienreiz datorā: kopīgie noteikumi abiem aģentiem un mācību vault) un "projektam" (AGENTS.md, CLAUDE.md, HANDOFF.md, atmina/, session-log, handoff sargs, git). Lieto, kad cilvēks saka "iestati stafeti", "sagatavo projektu abiem aģentiem", "pievieno Antigravity projektu Claude Code", "set up handoff", "init project for agents", vai kad projektā nav HANDOFF.md.
---

# Stafetes iestatīšana

Mērķis: lai jebkurš aģents (Claude Code vai Antigravity) var atvērt projektu, saprast, kur palika
iepriekšējais, un turpināt. Viss, kas jāzina abiem, dzīvo repo failos. Rīku privātā atmiņa
(Claude auto memory, Antigravity Knowledge) netiek izmantota kā kopīgā atmiņa.

Šabloni ir šī skilla mapē `templates/`, sargs ir `scripts/handoff_guard.py`. Šablonos `{{…}}` ir
vieta vērtībai: aizvieto visu kopā ar figūriekavām; ko nevari aizpildīt, raksti "nav" vai "nav zināms". Esošu failu nepārraksti: parādi cilvēkam, ko
pievienotu, un pievieno tikai pēc OK.

## Režīms "globāli" (vienreiz katrā datorā)

1. **Rīki.** Pārbaudi `git --version` un `python --version` (Windows arī `py --version`). Ja kāda nav,
   pasaki cilvēkam, kā uzstādīt (Windows: `winget install Git.Git`, `winget install Python.Python.3.12`),
   un neuzstādi pats bez OK.
2. **Iestatījumi.** Pajautā cilvēkam trīs lietas vienā jautājumā: valodu, atslēgu mapi (blakus
   projektiem, bet ne nevienā no tiem) un mācību vault ceļu. Ceļus pieraksti pilnus, bez `~`.
3. **Kopīgie noteikumi** — `~/.gemini/AGENTS.md` (to lasa Antigravity).
   - Ja faila nav: izveido no `templates/globalais-AGENTS.md`, aizpildi iestatījumus.
   - Ja ir: parādi, kuras sadaļas trūkst, un pievieno tās faila beigās pēc OK.
4. **Claude Code** — `~/.claude/CLAUDE.md`. Tā pirmajai rindai jābūt `@~/.gemini/AGENTS.md`
   (Claude Code to importē; slīpsvītras uz priekšu arī Windows).
   - Ja faila nav: izveido no `templates/globalais-CLAUDE.md`.
   - Ja ir: ieliec importa rindu kā pirmo rindu, pārējo saturu atstāj, pēc OK.
5. **Vault.** Ja vault mapes nav, iestati to ar skillu `macibu-cilpa` (režīms "iestatīt vault").
6. **Pārbaude.** Parādi abu failu pirmās rindas. Pasaki cilvēkam: jaunā sesijā abos rīkos pajautāt
   "kādi globālie noteikumi tev ir ielādēti?" — atbildē jābūt sadaļām no `~/.gemini/AGENTS.md`.

## Režīms "projektam" (katram projektam)

1. **Apskati, kas jau ir.** `git rev-parse --is-inside-work-tree`, `git status --short`, un vai ir
   `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`, `.agent/rules/`, `HANDOFF.md`.
   Izlasi tos. Antigravity noteikumus mapē `.agents/rules/` un failu `GEMINI.md` Claude Code nelasa.
2. **Git un bāzes commit.** Stafetes faili jākomitē atsevišķi no projekta esošā darba.
   - Ja nav repo: `git init`, `.gitignore` no `templates/gitignore` (ja `.gitignore` ir, pievieno
     trūkstošās atslēgu rindas). Pārbaudi, ka starp failiem nav atslēgu. Tad, ar cilvēka OK,
     komitē esošos projekta failus: `projekts: sākotnējais stāvoklis (pirms stafetes)`.
   - Ja repo ir, bet ir nekomitētas izmaiņas: jautā cilvēkam, vai tās komitēt kā bāzi vai atstāt.
     Bez OK tās nekomitē. Paliec uz esošā zara.
3. **AGENTS.md.** Ja nav: izveido no `templates/AGENTS.md`. Apraksta teikumus ņem no esošajiem
   failiem; ja nav skaidrs, pajautā cilvēkam vienu jautājumu. Ja ir: pievieno tikai bloku starp
   `<!-- stafete:sakums -->` un `<!-- stafete:beigas -->`.
4. **Antigravity noteikumi.** Ja `GEMINI.md` vai `.agents/rules/` satur noteikumus, kas vajadzīgi arī
   Claude, piedāvā tos pārnest uz `AGENTS.md` sadaļu "Projekta noteikumi" ar atzīmi `[no GEMINI.md]`.
   Pēc OK pārnes un no avota faila izņem pārnesto, atstājot rindu "Kopīgie noteikumi ir AGENTS.md".
   Antigravity lasa abus failus, tāpēc neizņemts noteikums būtu divreiz.
5. **CLAUDE.md.** Ja nav: izveido ar vienu rindu `@AGENTS.md`. Ja ir un tajā nav `@AGENTS.md`:
   ieliec to pirmajā rindā (ja ir `CLAUDE.md`, Claude Code `AGENTS.md` pats nelasa).
6. **Atmiņa.** Ja nav `atmina/`: izveido `atmina/00-indekss.md` no `templates/atmina-00-indekss.md`,
   kā arī `atmina/10-fakti.md` un `atmina/20-lemumi.md` tikai ar virsrakstu.
7. **HANDOFF.** Izveido `HANDOFF.md` no `templates/HANDOFF.md`. "Sesija sākās no" = "nav (pirmā sesija)";
   no nākamās nodošanas to vienmēr rēķina `git log -1 --format=%h -- HANDOFF.md`. Pirmo bloku aizpildi tikai ar pārbaudītiem faktiem: kas ir
   repo (git log, faili), ko cilvēks sauc par nākamo soli. Ko nezini, raksti "nav zināms".
   `docs/session-log.md` no `templates/session-log.md`.
8. **Sargs.** Kopē `scripts/handoff_guard.py` uz projekta `tools/handoff_guard.py` un palaid:
   `python tools/handoff_guard.py HANDOFF.md --field-regex "NĀKAMAIS"` (Windows arī `py`). Jābūt `OK`.
9. **Commit** stafetes failiem: `stafete: iestatīšana`.

**Pabeigts, kad:** sargs saka OK, `git status` ir tīrs (vai cilvēks izlēma atstāt konkrētas izmaiņas
nekomitētas), un cilvēks redz, kuri faili radīti un kuri mainīti.

## Ko nedarīt
- Nedzēs esošus noteikumu failus. Nepārnes Antigravity noteikumus un nekomitē svešu darbu bez OK.
- Neraksti atslēgas nevienā failā. Nepush.
