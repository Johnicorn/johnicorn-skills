# Stafete — darba metodika diviem aģentiem

> Jāņa Patmalnieka darba prakse, pārnesta cilvēkam, kurš sāk ar **Claude Code** (desktop lietotne)
> un turpina strādāt arī **Google Antigravity**. Abi aģenti strādā vienos un tajos pašos projektos
> un turpina viens otra darbu. Versija 0.1 · 2026-12-17.

## 0. Īsumā

1. **Patiesība dzīvo repo failos, ne aģenta galvā.** Ko vajag zināt abiem aģentiem, tas ir projekta
   mapē: `AGENTS.md`, `HANDOFF.md`, `atmina/`, `docs/`. Rīku privātajām atmiņām nav jāuzticas.
2. **Katra sesija sākas ar HANDOFF un beidzas ar HANDOFF un commit.** Nākamo sesiju var vadīt cits
   aģents citā rīkā, un viņam ir tikai faili un git.
3. **Aģenta teiktais ir hipotēze, līdz tas pārbaudīts.** "Gatavs" ir tikai pēc pārbaudes, un otrs
   aģents to var pārbaudīt vēlreiz (krusta pārbaude).
4. **Kļūda, kas netiek pierakstīta, atkārtojas.** Mācības iet Obsidian vault iesūtnē, likumus
   apstiprina cilvēks, un tie atgriežas noteikumos, ko lasa abi aģenti.

Viss pārējais šajā dokumentā ir šo četru lietu tehnika.

## 1. Kas kur dzīvo

| Fails vai mape | Kas tur | Claude Code | Antigravity |
|---|---|---|---|
| `~/.gemini/AGENTS.md` | Tavi globālie noteikumi, viena versija abiem | caur importu | lasa |
| `~/.claude/CLAUDE.md` | Rinda `@~/.gemini/AGENTS.md` + tikai Claude lietas | lasa | — |
| `<projekts>/AGENTS.md` | Projekta noteikumi un stafetes kārtība | caur `CLAUDE.md` | lasa |
| `<projekts>/CLAUDE.md` | Viena rinda `@AGENTS.md` | lasa | — |
| `<projekts>/HANDOFF.md` | Pašreizējais stāvoklis un nākamais solis, viens bloks | lasa | lasa |
| `<projekts>/atmina/` | Pārbaudīti fakti un lēmumi, kas der ilgāk par sesiju | lasa | lasa |
| `<projekts>/docs/plani/` | Apstiprinātie plāni ar "pabeigts, kad" | lasa | lasa |
| `<projekts>/docs/parbaudes/` | Krusta pārbaužu atskaites | lasa | lasa |
| `<projekts>/docs/session-log.md` | Sesiju saraksts, ģenerēts no git | lasa | lasa |
| `<projekts>/tools/handoff_guard.py` | Sargs, kas neļauj HANDOFF uzbriest | palaiž | palaiž |
| Mācību vault (Obsidian) | Mācību melnraksti, likumi | raksta | raksta |
| Claude auto memory | Claude privātās piezīmes | jā | **neredz** |
| Antigravity Knowledge, plāni sarunas mapē | Antigravity privātās piezīmes | **neredz** | jā |

Kāpēc tieši tā: Claude Code lasa `CLAUDE.md`, Antigravity lasa `AGENTS.md` un `GEMINI.md`.
`AGENTS.md` ir kopīgais fails, un `CLAUDE.md` to importē ar rindu `@AGENTS.md`. Tā noteikumi
nekad nesāk atšķirties, jo tie ir vienā failā. (Claude Code jaunākās versijas `AGENTS.md` lasa arī
pats, bet tikai tad, ja `CLAUDE.md` nav, tāpēc imports ir drošāks.)

## 2. Pirmā diena: uzstādīšana

Katram solim beigās ir pārbaude. Ja pārbaude nesakrīt, neej tālāk.

**2.1. Rīki.** Claude desktop lietotne ar Code cilni, Antigravity, Git un Python 3.
Windows: `winget install Git.Git` un `winget install Python.Python.3.12`.
Pārbaude: jaunā PowerShell logā `git --version` un `python --version` atbild ar versiju. Ja `python`
atver Microsoft Store vai neatbild, lieto `py` — Windows Python palaidēju; tad visās komandās `python` vietā raksti `py`.

**2.2. Skilli abos rīkos.** Vienkāršākais ceļš ir viens skripts, kas iekopē skillus abās vietās:

```powershell
git clone https://github.com/Johnicorn/johnicorn-skills "$HOME\johnicorn-skills"
```
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\johnicorn-skills\plugins\stafete\install.ps1"
```

Skripts kopē piecus skillus uz `~/.claude/skills/` (Claude Code) un `~/.agents/skills/` (Antigravity).
Pārbaude: jaunā sesijā katrā rīkā ieraksti `/` un sarakstā redzi `sesijas-sakums`.
Ja Antigravity tos neredz, palaid skriptu vēlreiz ar `-Targets "$HOME\.gemini\config\skills"`.
Atjaunināt: `git pull` repo mapē un palaid skriptu vēlreiz.

Claude Code skillus var uzstādīt arī kā spraudni (tad tie atjaunojas paši), sk. `README.md`.
Spraudņa skilli Claude sarakstā ir ar priekšvārdu, piem. `/stafete:sesijas-sakums`.
Izvēlies vienu ceļu, citādi Claude redzēs katru skillu divreiz.

**2.3. Globālie noteikumi.** Atver Claude Code jebkurā mapē un saki: *"Iestati stafeti globāli."*
Skills `stafetes-iestatisana` pajautās valodu, atslēgu mapi un vault ceļu, izveidos
`~/.gemini/AGENTS.md` un pievienos importa rindu `~/.claude/CLAUDE.md`. Esošus failus tas
nepārraksta: parāda, ko pievienotu, un gaida tavu OK.
Pārbaude: jaunā sesijā abos rīkos pajautā *"Kādi globālie noteikumi tev ir ielādēti?"*

**2.4. Atslēgu mape.** Viena mape blakus projektiem, bet ne nevienā no tiem (piem.
`C:\Projects\.secrets\`). Tikai tur. Ne projektā, ne vides mainīgajā, ne git, ne čatā.

**2.5. Mācību vault.** Saki: *"Iestati mācību vault."* Tad Obsidian → *Open folder as vault* → šī mape.

## 3. Esošie Antigravity projekti

Katram projektam vienreiz, Claude Code vai Antigravity, projekta mapē: *"Iestati stafeti šim projektam."*

Skills apskata, kas jau ir (`GEMINI.md`, `.agents/rules/`, git), un izveido trūkstošo:
`AGENTS.md`, `CLAUDE.md`, `HANDOFF.md`, `atmina/`, `docs/session-log.md`, `tools/handoff_guard.py`.
Ja projekts nav git repo, tas izdara `git init` un ar tavu OK vispirms komitē esošos failus kā bāzi
(`projekts: sākotnējais stāvoklis`), lai stafetes faili un tavs iepriekšējais darbs nesajauktos.
Ja Antigravity noteikumos (`.agents/rules/`) ir kaut
kas, kas vajadzīgs arī Claude, tas piedāvā to pārnest uz `AGENTS.md`, jo Claude Code šo mapi nelasa.
Pārnesto no `GEMINI.md` izņem, citādi Antigravity to lasītu divreiz.
Pirmais HANDOFF bloks apraksta, kas projektā ir tagad. Nezināmo tas atzīmē kā nezināmu.

Pārbaude: `python tools/handoff_guard.py HANDOFF.md --field-regex "NĀKAMAIS"` saka `OK`, un
`git log` rāda commit `stafete: iestatīšana`.

## 4. Sesijas cikls

| Brīdis | Ko saki aģentam | Kas notiek |
|---|---|---|
| Sākums | *"Lasi HANDOFF.md un turpini."* | `sesijas-sakums`: izlasa, pārbauda git, 5 rindās pasaka, kur esam, kas nesakrīt, ko iesaka |
| Uzdevums | *"Dari NĀKAMAIS (1)"* vai savu uzdevumu | Pirmā atbilde ir plāns ar "pabeigts, kad". Maksas, publicēšana vai neatgriezenisks solis — gaida tavu OK |
| Darbs | — | Commit pēc katras pabeigtas fāzes. Push tikai, kad tu palūdz |
| Beigas | *"Nodod darbu."* | `sesijas-nodosana`: jauns HANDOFF bloks, session-log, sargs, mācības, commit. Iedod frāzi nākamajai sesijai |

Trīs ieradumi, kas tur visu kopā:
- **Viens uzdevums = viena sesija.** Jauna, nesaistīta tēma ir jauna sesija. Ja saruna kļuvusi gara
  vai aģents sāk aizmirst un atkārtoties, *"Nodod darbu"* un sāc jaunu sesiju ar HANDOFF.
  Jāņa mērījumā 80 % desktop sesiju tēriņa radās brīžos, kad konteksts bija pāri 300 tūkstošiem tokenu.
- **Vienā mapē vienlaikus strādā viens aģents.** Pirms pārslēdzies uz otru rīku, pirmais nodod darbu un komitē.
- **Nekomitētas izmaiņas, ko HANDOFF neapraksta, nav pamestas.** Aģents jautā, pirms turpina.

## 5. Aģentu maiņa un lomu dalījums

Rīku var mainīt jebkurā brīdī, ja iepriekšējā sesija beidzās ar nodošanu. HANDOFF rinda
**NĀKAMĀ VIDE** saka, kurš rīks iesakāms nākamajam solim un kāpēc.

Jāņa ieteikums: plānošana ar Gemini, izpilde ar Claude Code. Tas strādā tikai tad, ja plāns nonāk
failā. Plāns, kas palicis čatā vai Antigravity sarunas mapē, otram aģentam neeksistē. Tāpēc:

| Posms | Kur | Kas paliek repo |
|---|---|---|
| Izpēte | NotebookLM (avoti, tīmeklis) | `docs/izpete/<tēma>.md`: secinājumi ar avotu saitēm. Aģenti NotebookLM neredz |
| Plāns | Antigravity (Gemini) | `docs/plani/<datums>-<tēma>.md`: soļi, izmaksas, "pabeigts, kad", ko darīt, ja iestrēgst |
| Izpilde | Claude Code | Kods, commit pēc fāzes, HANDOFF |
| Pārbaude | Otrs rīks, ne tas, kurš rakstīja | `docs/parbaudes/<datums>-<rīks>.md` |
| Mācības | Abi | Vault iesūtne |

## 6. Krusta pārbaude

Lai otrs aģents pārbauda pirmā darbu, atver otru rīku un saki: *"Pārbaudi iepriekšējā aģenta darbu."*
Skills `krusta-parbaude` ņem darba apjomu no HANDOFF (no sesijas sākuma commit līdz tagad), katru
apgalvojumu "izdarīts un pārbaudīts" un katru plāna kritēriju atkārto pats un dod spriedumu:
**apstiprināts**, **atspēkots** vai **nepārbaudāms**. Tas meklē arī to, ko neviens neapgalvoja:
izmaiņas ārpus plāna, izdzēstus vai vājinātus testus, atslēgas diff. Pārbaudītājs neko nelabo; labojumi
ir nākamās sesijas darbs.

Kāpēc cits rīks: cits modelis redz citas kļūdas. Darbs, kas atbilst specifikācijai, vēl nav darbs bez kļūdām.

## 7. Atmiņa: kur kas glabājas

| Kas | Kur | Noteikums |
|---|---|---|
| Kā strādāt (noteikumi) | `AGENTS.md` | Īsi. Ja kāds noteikums vajadzīgs tikai vienam failu tipam, tas nav šeit |
| Kur esam tagad | `HANDOFF.md` | Viens bloks, aizstāj katru sesiju, ≤150 rindas |
| Kas noticis agrāk | `docs/session-log.md` + `git show <commit>:HANDOFF.md` | Ģenerē no git, ar roku neraksta |
| Fakti un lēmumi uz ilgu laiku | `atmina/` | Tikai tavs apstiprināts vai aģenta pārbaudīts fakts, ar `[datums · avots]` |
| Mācības | Vault iesūtne | Melnraksts; likums tikai pēc tavas ratifikācijas |
| Atslēgas | Atslēgu mape | Nekad nevienā no augstāk minētajiem |

Galvenais atmiņas likums: **atmiņā nonāk tikai fakts ar izcelsmi.** Aģenta minējums, kas
ierakstīts atmiņā, nākamajā sesijā izskatās pēc fakta, un kļūda sāk vairoties.

## 8. HANDOFF sīkāk

Šablons ir `skills/stafetes-iestatisana/templates/HANDOFF.md`. Bloka daļas:

- **Virsraksts** `## Pašreizējais stāvoklis · datums · rīks un modelis`: kurš rakstīja un kad.
- **Sesija sākās no** `<hash>`: pēdējais commit, kas mainīja HANDOFF pirms šīs sesijas
  (`git log -1 --format=%h -- HANDOFF.md`). Pārbaudītājs no tā zina, kuru darbu skatīt (`git diff <hash>..HEAD`).
- **Izdarīts un pārbaudīts** (ar pārbaudi) un **Nav pabeigts vai nav pārbaudīts**: atsevišķi, lai
  nepārbaudītais neizskatās pēc fakta.
- **Lēmumi un fakti**: kas izlēma, kad, citāts.
- **Atvērts vai bloķēts**: precīza komanda un kas to atteica.
- **NĀKAMAIS**, **NĀKAMĀ VIDE**, **PĀRBAUDE**, **MĀCĪBAS** (vault fails vai "nav").
- Pēdējā rinda `ARCHIVE SENTINEL`: zem tās neko nepievieno.

Kāpēc viens bloks un sargs: Jāņa projektā HANDOFF izauga līdz 492 KB, jo norādi
"atjauno augšējo bloku" aģenti saprata kā "pievieno jaunu bloku". Katra sesija vilka sev līdzi
visu vēsturi. Sargs `tools/handoff_guard.py` krīt, ja `## ` virsrakstu nav tieši viens,
ja fails pārsniedz 150 rindas vai 16 KB, vai ja trūkst `NĀKAMAIS` vai sentineļa. Ja sargs krīt, labo
HANDOFF, ne sargu.

## 9. Mācības caur Obsidian

```
sesija ──► kļūda / labojums / pārsteigums
              │
              ├── jau ir likums? ──► viena pierādījuma rinda  inbox/_pieradijumi.md
              └── nav ──────────────► melnraksts  inbox/<datums>-<nosaukums>.md  (status: draft)
                                          │
              ratifikācija (atsevišķa sesija vault mapē, tu izlem katru grupu)
                                          │
              ├── jauns likums / papildinājums ──► likumi/<tēma>.md + rinda _likumi.md (≤20)
              └── noraidīts ─────────────────────► macibas/ ar iemeslu
                                          │
              likums, kas jāzina katrā sesijā ──► viena rinda ~/.gemini/AGENTS.md (ar tavu OK)
```

- **Ierakstīt:** to dara `sesijas-nodosana` automātiski (caur `macibu-cilpa`), ja sesijā radās mācība.
  Var arī tūlīt: *"Ieraksti mācību: …"*.
- **Ratificēt:** reizi nedēļā vai kad iesūtnē ir ~10 melnraksti. Atver aģentu vault mapē un saki
  *"Ratificē mācības."* Aģents sagrupē un iesaka, tu izlem. Bez tava vārda nekas nekļūst par likumu.
- **Kāpēc rādītājs ar griestiem 20:** noteikumi, kas ielādējas katrā sesijā, ir ierobežots budžets.
  Divdesmit asi likumi strādā labāk nekā simts izplūduši.
- Obsidian ir skats: tajā ērti lasīt, meklēt un sekot saitēm `[[...]]`. Faili ir parasts markdown,
  un aģenti tos raksta tieši.

## 10. Noteikumi un to cēloņi

Katrs globālais noteikums radās no reāla gadījuma. Cēlonis palīdz atcerēties, kāpēc noteikums nav jāapiet.

| Noteikums | Kāpēc (Jāņa pieredze) |
|---|---|
| Publicē tikai build mapi, nekad visu projektu | Publicējot visu mapi, publiskā lapā nonāca fails ar dzīvām API atslēgām |
| Atslēgas tikai vienā mapē | Novecojusi atslēga vidē aizēnoja derīgo, un kļūda "API key not valid" parādījās uz derīgas atslēgas |
| Maksas izsaukums tikai ar OK konkrētai partijai | Attēli caur citu, neapstiprinātu API maksāja četras reizes dārgāk nekā caur apstiprināto ceļu |
| Ja atļauja atteikta, apstājies | Aģenti, kam atteica darbību, to apgāja ar skripta failu vai citu komandu |
| Viens zars, commit pēc katras fāzes | Sesijas, kas katra veidoja savu zaru, sadalīja projektu slēptās paralēlās versijās |
| Paveikto raksti tikai pēc pārbaudes | Nepārbaudīts HANDOFF apgalvojums tika pateikts cilvēkam kā fakts un izjauca uzticību |
| HANDOFF viens bloks, sargs pirms commit | 492 KB HANDOFF (8. sadaļa) |
| Viens uzdevums = viena sesija | 80 % desktop sesiju tēriņa radās pie konteksta pāri 300 tūkstošiem tokenu |
| Palīga vai cita aģenta atbilde ir hipotēze | Princips, ne gadījums: pārliecināts teksts izskatās vienādi, vai tas ir patiess vai ne |

Pilns noteikumu teksts: `skills/stafetes-iestatisana/templates/globalais-AGENTS.md`.

## 11. Ja kaut kas noiet greizi

1. **Apturi** aģentu (Stop poga vai `Esc`). Neļauj tam cilpot.
2. **Sašaurini:** viens solis, kura rezultātu var uzreiz pārbaudīt.
3. **Liec izskaidrot** cilvēka valodā, ko tas dara un kā to pārbaudīs, pirms turpina.
4. **Plāns pirms koda:** sarežģītai problēmai vispirms izpēte un plāns, tad izpilde.
5. **Atgriez failus ar git:** `git diff` parāda izmaiņas, `git restore <fails>` atgriež pēdējo commit.
   Tāpēc commit pēc katras fāzes.
6. **Jauna sesija + HANDOFF**, ja aģents sācis aizmirst. Tas ir lētāk nekā turpināt.
7. Ja tā pati kļūda atkārtojas otrreiz, apstājies un pieraksti mācību.

## 12. Nākamais līmenis (kad pamati strādā)

Jāņa paša vidē daļu no šī dara automātika, ne atmiņa: Claude Code hooks pie sesijas sākuma
atgādina par karti un iesūtni, pēc HANDOFF labojuma atgādina par mācībām, un konteksta sargs
pasaka, kad laiks nodot darbu. Lēti palīgi (subagents) dara plašo lasīšanu. Noteikumi, kas attiecas
tikai uz noteiktiem failiem (testi, skripti), ielādējas tikai tad, kad aģents strādā ar tiem
(`.claude/rules/` ar `paths:`). Antigravity arī ir hooks (`.agents/hooks.json`). To visu ir vērts
ieviest tikai tad, kad sesijas cikls jau ir ieradums.

## 13. Zināmie ierobežojumi (godīgi)

- Antigravity ceļi (`~/.gemini/AGENTS.md`, `~/.agents/skills/`) ir no Antigravity dokumentācijas
  2026-12-17. Uz īstas Antigravity instalācijas tie šajā versijā vēl nav pārbaudīti. Pēc
  uzstādīšanas izpildi 2. sadaļas pārbaudes.
- Vai `agy plugin install` saprot šī repo spraudņa formātu, nav pārbaudīts; tāpēc ir kopēšanas skripts.
- Antigravity plāni un piezīmes glabājas ārpus projekta mapes (pēc trešo pušu aprakstiem), tāpēc
  tie nav kopīga atmiņa.
- Sargs prasa Python. Bez Python `sesijas-nodosana` pārbauda HANDOFF formu ar roku.
