# Stafete — īsumā

**Kas tas ir.** Darba kārtība un pieci skilli, kas ļauj diviem AI aģentiem, **Claude Code** un
**Google Antigravity**, pārmaiņus strādāt vienā projektā. Katrs turpina no vietas, kur otrs apstājās,
un nekas nepazūd. Tā ir Jāņa Patmalnieka ikdienas prakse, pārnesta tā, lai to var ieviest no nulles.

**Kam.** Cilvēkam, kurš strādā ar abiem rīkiem. Piemēram, tikko uzstādījis Claude Code desktop lietotni,
bet projekti līdz šim veidoti Antigravity. Der arī tad, ja strādā tikai ar vienu rīku, bet aģents
starp sesijām "aizmirst", kur palika.

## Kādas problēmas tas risina

| Problēma | Risinājums |
|---|---|
| Jauns aģents nezina, kur iepriekšējais palika | Katra sesija beidzas ar `HANDOFF.md`: viens bloks ar stāvokli un nākamo soli |
| Katram rīkam sava atmiņa, un otrs to neredz | Viss kopīgais glabājas projekta failos: noteikumi, stāvoklis, fakti, plāni |
| Aģents saka "gatavs", bet nav pārbaudījis | "Gatavs" tikai ar pārbaudi, un otrs aģents to var pārbaudīt vēlreiz |
| Tās pašas kļūdas atkārtojas | Mācības nonāk Obsidian vault, cilvēks tās apstiprina, un tās kļūst par noteikumiem |

## Kas iekšā

- **5 skilli**, kas darbojas abos rīkos:
  - `stafetes-iestatisana`: vienreizēja uzstādīšana datoram un katram projektam;
  - `sesijas-sakums`: sesijas sākums;
  - `sesijas-nodosana`: darba nodošana sesijas beigās;
  - `krusta-parbaude`: viens aģents pārbauda otra darbu;
  - `macibu-cilpa`: mācību ierakstīšana un apstiprināšana.
- **Šabloni** projekta un globālajiem noteikumiem, HANDOFF un atmiņai.
- **Sargs**: mazs skripts, kas neļauj HANDOFF uzbriest.
- **Instalēšanas skripti** abiem rīkiem.
- **[BLUEPRINT.md](BLUEPRINT.md)**: pilna metodika ar pamatojumiem.

## Ikdienā pietiek ar trim frāzēm

1. *"Lasi HANDOFF.md un turpini."* (sesijas sākumā)
2. *"Nodod darbu."* (sesijas beigās un pirms rīka maiņas)
3. *"Pārbaudi iepriekšējā aģenta darbu."* (kad otram aģentam jāpārbauda pirmā darbs)

## Statuss

Versija 0.1, 2026-12-17. Visi pieci skilli izmēģināti divos testos ar Claude Code pagaidu projektā.
Uz īsta Antigravity tie vēl nav izmēģināti; Antigravity ceļi ņemti no tā dokumentācijas.
Uzstādīšana: [README.md](README.md).
