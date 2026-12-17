---
name: krusta-parbaude
description: Krusta pārbaude — viens aģents pārbauda cita aģenta (piem. Claude Code pārbauda Antigravity/Gemini darbu vai otrādi) paveikto pret HANDOFF.md apgalvojumiem un plāna kritēriju "pabeigts, kad". Atkārto pārbaudes, dod spriedumu katram apgalvojumam, neko nelabo un ieraksta atskaiti docs/parbaudes/. Lieto, kad cilvēks saka "pārbaudi iepriekšējā aģenta darbu", "krusta pārbaude", "review", "vai tas tiešām strādā", vai kad HANDOFF rindā PĀRBAUDE ir "nav veikta".
---

# Krusta pārbaude

Pārbaudītājs meklē iemeslu darbu noraidīt, ne apstiprināt. Cits modelis redz citas kļūdas, tāpēc
pārbaude ir visvērtīgākā, ja to dara cita rīka aģents nekā tas, kurš rakstīja kodu.
Atbilstība specifikācijai vēl nenozīmē, ka kļūdu nav.

## Soļi

1. **Apjoms.** Pārbaudāmais darbs ir no `HANDOFF.md` lauka "Sesija sākās no" līdz pēdējam commit,
   kas mainīja HANDOFF. Ja ir nekomitētas izmaiņas, apstājies un jautā: pārbauda tikai komitētu darbu.
   - commiti: `git log --oneline <sākums>..HEAD`
   - kods bez nodošanas failiem: `git diff --stat <sākums>..HEAD -- . ":(exclude)HANDOFF.md" ":(exclude)docs"`
2. **Apgalvojumi.** Izraksti sarakstu: katrs punkts no "Izdarīts un pārbaudīts" un, ja HANDOFF norāda
   plānu, katrs plāna "pabeigts, kad" kritērijs. Ja plāna nav, apgalvojumi ir tikai no HANDOFF, un
   atskaitē to pasaki.
3. **Pārbaudi katru.** Pats atkārto norādīto pārbaudi (komandu, testu, lapas atvēršanu). Spriedums:
   - **apstiprināts** — pats redzēji rezultātu; norādi komandu un izvadi;
   - **atspēkots** — rezultāts atšķiras; norādi, kā;
   - **nepārbaudāms** — nav iespējams atkārtot (pasaki, kāpēc). Tas ir derīgs spriedums, neminē.
4. **Meklē arī to, ko neviens neapgalvoja:**
   - faili, kas mainīti ārpus plāna vai HANDOFF aprakstītā apjoma;
   - izdzēsti vai vājināti testi, izslēgtas pārbaudes, `TODO`, ar roku ierakstītas "gaidāmās" vērtības;
   - atslēgas, `.env`, personas dati diff;
   - pārbaude, kas iziet arī tad, ja funkcija nestrādā (negatīvam testam vajag pozitīvo pāri).
5. **Nelabo.** Atrasto ieraksti; labošana ir nākamās sesijas darbs ar savu plānu. Izņēmums: cilvēks
   skaidri palūdz labot uzreiz.
6. **Atskaite** failā `docs/parbaudes/<GGGG-MM-DD>-<rīks>.md`:

   ```
   # Krusta pārbaude · <datums> · <tavs rīks un modelis>
   Pārbaudīts: <hash>..<hash> (<N> commiti) · Plāns: <ceļš vai "nav — apgalvojumi tikai no HANDOFF">
   | # | Apgalvojums | Spriedums | Pierādījums |
   |---|---|---|---|
   ## Atrasts ārpus apgalvojumiem
   ## Ko šī pārbaude nesedz
   ## Ieteikums: pieņemt / pieņemt ar labojumiem / noraidīt
   ```
7. **Nodošana** ar skillu `sesijas-nodosana`, atskaiti komitējot **tajā pašā** commit kā HANDOFF:
   - "Sesija sākās no": kā jebkurā nodošanā, `git log -1 --format=%h -- HANDOFF.md` pirms šī commit;
   - "Izdarīts un pārbaudīts": krusta pārbaude ar spriedumu skaitu un atskaites ceļu;
   - iepriekšējā bloka atvērtos punktus pārnes;
   - **PĀRBAUDE:** spriedums un atskaites ceļš; **NĀKAMAIS:** vajadzīgie labojumi (vai nākamais
     plāna solis, ja viss apstiprināts).

**Pabeigts, kad:** katram apgalvojumam ir spriedums ar pierādījumu, atskaite ir komitēta, un HANDOFF
rindā PĀRBAUDE ir atsauce uz to.
