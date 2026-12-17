# Stafete

Aģentu stafete: **Claude Code** un **Google Antigravity** pārmaiņus strādā vienā projektā un turpina
viens otra darbu. Katra sesija sākas ar `HANDOFF.md` un beidzas ar jaunu HANDOFF bloku un commit.
Otrs aģents var pārbaudīt pirmā darbu, un mācības caur Obsidian vault kļūst par noteikumiem.

Īsumā, kas tas ir un kam: [BRIEF.md](BRIEF.md). Pilna metodika ar pamatojumiem: [BLUEPRINT.md](BLUEPRINT.md).

## Skilli

| Skills | Kad | Ko saki |
|---|---|---|
| `stafetes-iestatisana` | Vienreiz datorā un vienreiz katram projektam | *"Iestati stafeti globāli"* / *"…šim projektam"* |
| `sesijas-sakums` | Katras sesijas sākumā | *"Lasi HANDOFF.md un turpini"* |
| `sesijas-nodosana` | Katras sesijas beigās un pirms rīka maiņas | *"Nodod darbu"* |
| `krusta-parbaude` | Kad otram aģentam jāpārbauda pirmā darbs | *"Pārbaudi iepriekšējā aģenta darbu"* |
| `macibu-cilpa` | Kad radās mācība; ratifikācija vault sesijā | *"Ieraksti mācību"* / *"Ratificē mācības"* |

Skilli ir rakstīti pēc atvērtā Agent Skills formāta (`SKILL.md` ar `name` un `description`), ko
lasa gan Claude Code, gan Antigravity.

## Uzstādīšana

### A. Abiem rīkiem ar vienu skriptu (ieteicams iesācējam)

Windows (PowerShell):

```powershell
git clone https://github.com/Johnicorn/johnicorn-skills "$HOME\johnicorn-skills"
```
```powershell
powershell -ExecutionPolicy Bypass -File "$HOME\johnicorn-skills\plugins\stafete\install.ps1"
```

macOS / Linux:

```bash
git clone https://github.com/Johnicorn/johnicorn-skills ~/johnicorn-skills && bash ~/johnicorn-skills/plugins/stafete/install.sh
```

Skripts kopē skillus uz `~/.claude/skills/` (Claude Code) un `~/.agents/skills/` (Antigravity).
Ja Antigravity skillus neredz, palaid skriptu ar mērķi `~/.gemini/config/skills`.
Atjaunināt: `git pull` repo mapē un palaid skriptu vēlreiz.

### B. Claude Code kā spraudnis (atjaunojas pats)

Terminālī (ja `claude` komandas nav, uzstādi to: `irm https://claude.ai/install.ps1 | iex`):

```powershell
claude plugin marketplace add Johnicorn/johnicorn-skills
```
```powershell
claude plugin install stafete@johnicorn-skills
```

Spraudnis parādās arī Claude desktop lietotnē; tā skilli sarakstā ir ar priekšvārdu, piem.
`/stafete:sesijas-sakums`. Antigravity skillus tad uzstādi ar A skriptu, norādot
tikai Antigravity mapi: `install.ps1 -Targets "$HOME\.agents\skills"`.
Neizmanto A un B Claude Code vienlaikus, citādi katrs skills būs divreiz.

## Pēc uzstādīšanas

1. Jaunā sesijā: *"Iestati stafeti globāli."* (noteikumi abiem aģentiem un mācību vault)
2. Katrā projektā: *"Iestati stafeti šim projektam."*
3. Tālāk katra sesija: *"Lasi HANDOFF.md un turpini"* → darbs → *"Nodod darbu"*.

## Licence

MIT (sk. repo `LICENSE`).
