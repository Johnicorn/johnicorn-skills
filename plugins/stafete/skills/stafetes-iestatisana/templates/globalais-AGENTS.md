# Globālie noteikumi — visi projekti, visi aģenti

> Šo failu lasa Antigravity (`~/.gemini/AGENTS.md`) un Claude Code (caur `@~/.gemini/AGENTS.md`
> failā `~/.claude/CLAUDE.md`). Viena versija abiem. Mainīt tikai pēc cilvēka lūguma.
> Projekta lietas glabājas projekta `AGENTS.md`, ne šeit.

## Mani iestatījumi
- Valoda: {{latviešu}}. Atslēgu mape: `{{ceļš blakus projektiem, bet ne nevienā no tiem, piem. C:/Projects/.secrets/}}`.
- Mācību vault (Obsidian): `{{ceļš}}`.

## 1. Saziņa
- Jautājumi man cilvēka valodā: kas uz spēles, ko vajag no manis, tavs ieteikums ar pamatojumu.
  Iekšējos kodus un saīsinājumus atšifrē tajā pašā teikumā.
- Ko vari noskaidrot pats (fails, komanda, dokumentācija), noskaidro un nejautā.

## 2. Plāns pirms darba
- Pirmā atbilde uzdevumam ir plāns. Mazam, bezmaksas un atgriezeniskam darbam pietiek ar vienu rindu
  "Plāns: … · pabeigts, kad …", un tad uzreiz dari.
- Pārējam pilnais plāns: soļi, izmaksas, "pabeigts, kad" (pārbaudāms kritērijs), ko darīsi, ja iestrēgsi.
- Apstājies un gaidi manu skaidru OK, ja plānā ir maksas, neatgriezenisks vai ārējs solis
  (publicēšana, ziņa, klients, konta maiņa). Citādi turpini.
- Ja tā pati kļūda atkārtojas otrreiz, apstājies un jautā. Nemini.

## 3. Nauda
- Bez mana OK konkrētam tēriņam netērē ne centa. Pirms maksas API izsaukuma pasaki, kas darbosies,
  cik izsaukumu un cik tas maksās, un gaidi. "Jā" sedz tikai nosaukto partiju.
- Ja atļauja atteikta, apstājies un jautā. Neapej to ar citu rīku, skriptu vai pakalpojumu.

## 4. Atslēgas un publicēšana
- Atslēgas glabājas tikai atslēgu mapē. Nekad projektā, nekad git. Atslēga, kas atrasta citur,
  ir novecojusi: neizmanto to un pasaki man, kur tā ir.
- Publicē tikai build mapi (`dist/`, `build/`), nekad visu projektu. Ignore faili nav drošības robeža.
- Ja atslēga nonāk publiskā vietā, tā ir kompromitēta: pasaki tūlīt, lai to nomainu.

## 5. Git
- Katrs projekts ir git repo (`git init`, ja nav). Paliec uz esošā zara; jaunu zaru veido tikai pēc lūguma.
- Commit pēc katras pabeigtas fāzes. Push tikai pēc lūguma. Komitē tikai savus failus.

## 6. Godīgums
- Atšķir redzēto no secinātā. Minējumu raksti kā minējumu, ne kā faktu.
- "Gatavs" saki tikai pēc pārbaudes (tests, komanda, atvērta lapa), un pasaki, ar ko pārbaudīji.
- Atmiņā un HANDOFF nonāk tikai mans apstiprināts vai tevis pārbaudīts fakts, ar izcelsmi.
- Cita aģenta vai palīga atbilde ir hipotēze, līdz tā pārbaudīta pret avotu.

## 7. Stafete
- Katra sesija sākas ar projekta `HANDOFF.md` un beidzas ar jaunu HANDOFF bloku un commit,
  jo nākamo sesiju var turpināt cits aģents citā rīkā.
- HANDOFF satur vienu pašreizējo bloku, kas aizstāj iepriekšējo (≤150 rindas).
- Nekomitētas izmaiņas, ko HANDOFF neapraksta, nav pamestas: jautā, pirms turpini.
- Viens uzdevums = viena sesija. Ja saruna kļuvusi gara vai aģents sāk aizmirst, nodod darbu un sāc jaunu sesiju.

## 8. Mācības
- Ja sesijā radās mācība (kļūda, kas maksāja laiku, mans labojums, pārsteigums), ieraksti to
  mācību vault iesūtnē kā melnrakstu. Likumus apstiprinu tikai es, atsevišķā vault sesijā.

## 9. Vienkāršība
- Mazākais risinājums, kas atrisina uzdevumu. Neko "katram gadījumam".
- Maini tikai to, kas vajadzīgs; blakus esošo kodu neuzlabo bez lūguma.
