# TechBuilds VR — Publieke Website (`webdesign` v2.9.0)

**Merknaam:** TechBuilds VR  
**Tagline:** *Veilig trainen. Vakbekwaam bouwen.*  
**Domein & E-mail:** `https://www.techbuildsvr.nl` · `info@techbuildsvr.nl`  
**Positionering:** Ontwikkelaar van **algemene technische VR-applicaties** volgens Nederlandse en Europese veiligheidsrichtlijnen (géén merk- of typespecifieke knoppencursussen) voor techniekonderwijs en bedrijfsscholen — met een rustige, overzichtelijke voorpagina (*Less is more* / KISS) die breed inzetbare technische VR-applicaties centraal stelt (**Elektrotechniek VR**, **VR-applicaties op maat** voor installatie, klimaat, mechatronica en metaal, én **Draaibank VR**), aangestuurd via het lichte **Docent Dashboard** op de 13,1-inch docenttablet of mobiele VR-kar (`Bril 01 t/m Bril 10` of `Bril 20`).  
**Vormgeving:** Heldere afgeronde vlakken in de officiële TechBuilds VR *Engineering Blue* huisstijl (`#0B5ED7` Engineering Cobalt, `#0849AC` Cobalt Hover, `#0B192C` Deep Steel Navy, `#122640` Machined Navy, `#F2F6FA` Blueprint Paper, `#FFFFFF` Pure Surface)

---

## 1. Overzicht van de pagina's

Deze map bevat de volledige, zelfstandige website in **HTML5, CSS en JavaScript** (inclusief lokale lettertypen `Space Grotesk`, `Inter` en `JetBrains Mono`, officiële `.svg`-logo's in `assets/img/logo/`, de nieuwste geoptimaliseerde `.webp`-renders van **Draaibank VR**, **Elektrotechniek VR**, **Docent Dashboard** en merkneutrale hardwarefoto's in `assets/img/`, PDF-productblad, `CNAME` en `.nojekyll`). Alle teksten en schermafbeeldingen zijn geschreven in natuurlijk, helder Nederlands voor vakdocenten, teamleiders en praktijkopleiders — 100% vrij van externe merknamen of intern ontwikkeljargon.

| Bestand | Inhoud |
| :--- | :--- |
| `index.html` | **Over ons (`1e menu-item`, KISS-indeling):** Rustige landingspagina zonder draaibank op de voorgrond, gericht op het ontwikkelen van **technische VR-applicaties voor het praktijklokaal** (**01. Elektrotechniek VR**, **02. VR-applicaties op maat** voor installatie, klimaat & mechatronica, en **03. Draaibank VR**), gevolgd door de **keuze voor school tussen mobiele VR-kar of losse docenttablet** met **Docent Dashboard** (apps en scenario klaarzetten, pas meekijken zodra de student rechtsboven in VR op *Hulp nodig* tikt, en gezamenlijk afsluiten). |
| `modules.html` | **VR-applicaties (`2e menu-item`):** Centrale overzichtspagina met **Elektrotechniek VR** op 1, **Draaibank VR** op 2, de losse extra applicatielicentie (`+ € 2.499,-` per jaar excl. BTW) en het podium voor **technische VR-applicaties op maat** over vier vakdomeinen (*Elektrotechniek & Energie*, *Installatie & Klimaat*, *Mechatronica & Industrie* en *Metaal & Verspaning*). |
| `training-elektrotechniek.html` | **Elektrotechniek VR — Groepenkast:** Drie doe-oefeningen (*Veiligheidscheck met uitleg*, *Meterkast aansluiten zonder hulp*, *Chaos-kast herstellen*), plus toets, korte optionele theorie en resultatenoverzicht. Realistische aders in bruin, blauw en geel-groen. Geen bevoegdheid, geen VOP/VP/IV-aanwijzing en geen certificaat. |
| `maatwerk.html` | **Technische VR-applicaties op maat:** Ontwikkeltraject (gemiddeld 6 tot 10 weken) voor nieuwe technische VR-applicaties op maat — zoals warmtepomp- en klimaatopstellingen, schakel- en verdelerkasten, afgeschermde oefenlijnen of verspanende machines — volledig volgens NL- en EU-richtlijnen en direct te begeleiden via hetzelfde Docent Dashboard. |
| `training-draaibank.html` | **Draaibank VR — De 3 onderdelen (NL & EU-richtlijnen):** Voorzien van alle 10 nieuwste `1600×960` VR-renders: het onbelemmerde XL-keuzemenu, de rondleiding *Wegwijs op de draaibank*, **Onderdeel 1 — De Buddy Check** (breedbeeld `1440×900` 6-tegels scherm rechts, werkhandschoenen uit bij stap 5 en 3D-oorbellen, horloge en ringen met **1 klik** in het bakje *Sieraden*), **Onderdeel 2 — Voorbereiden & veiligheid** (compacte machine vrij van het scherm, gespiegelde 3D-controllers & noodstopoefening) en **Onderdeel 3 — Praktijkgebruik (5 werkstukken)** met verplichte **Fase 1/2 voorbereidende check** + **Fase 2/2 draaien, meten bij 0 RPM & `2,5×` Nonius-loep** (*Arbobesluit Hoofdstuk 7*, *Machinerichtlijn 2006/42/EG*, *Machineverordening (EU) 2023/1230*, *EN ISO 23125* en *EN ISO 13850*). |
| `docentapp-tablet.html` | **Docent Dashboard (`3e menu-item`):** De docent ziet en bestuurt alle brillen vanaf de tablet. Koppelen gaat eenmalig via een USB-C-kabel en daarna draadloos. De docent-PIN is alleen een noodoptie. Geen namen van leerlingen; lesgegevens blijven lokaal. De tablet met 5G is de hotspot tot ongeveer 10 brillen; daarboven een eigen router. Een gedeeld schoolnetwerk alleen via een VLAN van de school-ICT. De verbinding is niet versleuteld. |
| `prijzen-contact.html` | **Pakketten en prijzen (`4e menu-item`):** Heldere keuze tussen **Optie 1 startpakket met docenttablet** (`€ 6.999,-` in jaar 1: tablet, 1 VR-bril, 1 applicatie 1 jaar voor een onbeperkt aantal VR-brillen en 1 jaar service en onderhoud; daarna `€ 3.499,-/jr` inclusief de eerste applicatie en service en onderhoud van de tablet), **Optie 2 VR-Kar 10** (`€ 15.000,-` + `€ 2.500,-/jr`) en **Optie 3 VR-Kar 20** (`€ 25.000,-` + `€ 3.500,-/jr`), met keuze uit **Elektrotechniek VR** óf **Draaibank VR** (`+ € 2.499,-` per jaar excl. BTW voor een extra applicatielicentie). | 
| `privacy.html` | **Privacy (AVG):** Geen cookies, geen analytics, niets van buiten. Het contactformulier opent alleen het eigen mailprogramma. Bewaartermijn, rechten en een korte alinea over de VR-apps (geen leerlingnamen, lesgegevens lokaal, de school is verantwoordelijk). |

---

## 2. Lokaal bekijken of publiceren

1. **Direct lokaal testen:**
   ```bash
   python3 -m http.server 8123 --directory .
   ```
2. **GitHub Pages (`www.techbuildsvr.nl`):** `CNAME` en `.nojekyll` staan klaar in de hoofdmap. Publicatie loopt vanaf de branch `main`. Niet mergen zonder goedkeuring van de eigenaar: de site gaat dan meteen live.
3. **Onderwijs- & veiligheidsmelding (`AC24`):** Op elke pagina, in het PDF-productblad en op het A4-praktijkoverzicht staat duidelijk vermeld dat een VR-applicatie dient als algemene praktijkvoorbereiding en nooit de persoonlijke instructie, begeleiding en vrijgave door een bevoegd vakdocent bij de echte installatie, kast of machine vervangt. Draaibank VR is daarbij uitdrukkelijk een aanvulling en vervangt geen praktijkinstructie, toezicht van de docent of machinekeuring.

---

## 3. Verkleinde bestanden (bouwen)

De pagina's laden `assets/css/site.min.css` en `assets/js/main.min.js`. Dat zijn verkleinde versies van `assets/css/styles.css` (met de tokens erin) en `assets/js/main.js`. **Pas altijd de bronbestanden aan en draai daarna** `bash tools/build.sh` **en commit ook de `.min`-bestanden.** Het script heeft Node.js nodig.

---

## Changelog

### Extra applicatielicentie (22 december 2026)

- **Extra applicatielicentie** (2e, 3e training, enz.): `€ 2.499,-` per jaar excl. btw, voor een onbeperkt aantal VR-brillen. Dit vervangt de oude `€ 5.000,-` eenmalig.
- **Startpakket met docenttablet:** jaar 1 blijft `€ 6.999,-` excl. btw. Vanaf jaar 2 blijft `€ 3.499,-` per jaar excl. btw, inclusief de eerste applicatie en service en onderhoud van de tablet.
- **Rekenvoorbeelden:** 1 jaar startpakket + extra training = `€ 6.999,-` + `€ 2.499,-` = `€ 9.498,-`. Over 3 jaar: `€ 6.999,-` + 2 × `€ 3.499,-` + 3 × `€ 2.499,-` = `€ 21.494,-`. De extra licentie telt elk gekozen jaar mee, ook jaar 1.
- VR-kar 10 (`€ 15.000,-`) en VR-kar 20 (`€ 25.000,-`) blijven gelijk. Een extra training naast een kar kost ook `€ 2.499,-` per jaar.

### Prijzen startpakket (22 december 2026)

- **Startpakket met docenttablet:** jaar 1 is `€ 6.999,-` excl. btw. Daarin zitten de docenttablet, 1 VR-bril, 1 applicatie voor 1 jaar voor een onbeperkt aantal VR-brillen, en 1 jaar service en onderhoud van de tablet.
- **Vanaf jaar 2:** `€ 3.499,-` per jaar excl. btw, als één jaarbedrag voor de applicatie (onbeperkt aantal VR-brillen) en service en onderhoud van de tablet.
- VR-kar 10, VR-kar 20 en de extra standaardtraining (`€ 5.000,-`) zijn niet gewijzigd.

### v2.9.1

- **Teksten:** herschreven naar nuchter Nederlands voor mbo-docenten en teamleiders. Herhaling van netwerkdetails, PIN en certificaten is teruggebracht. Netwerk staat op de pagina Docent Dashboard en in de FAQ. Elke pagina heeft één korte onderwijsdisclaimer.
- **Beloftes:** reactietijd is "meestal binnen twee werkdagen". Maatwerk heeft "doorlooptijd in overleg, afhankelijk van de opstelling". Ongeverifieerde claims (live meekijken naast een 2D-schema, tekenpen, A4-rapport, alles in één keer afsluiten, twee knoppen) zijn vervangen door wat er wel in zit: oefen- en toetsmodus, offline Nederlandse uitleg, oefenminuut, stap-voor-stap voortgang, live overzicht, starten/pauzeren en korte berichten.
- **Taal:** interne codes en changelog-taal eruit. Menu en lopende tekst gebruiken "VR-trainingen". Footer-slogan is nuchter. KvK, adres en btw blijven `volgt`.
- Het Productblad-PDF is niet aangepast.

### v2.9.0

- **Teksten:** in gewoon Nederlands herschreven (je/jullie, geen streepjes als zinsscheiding, geen versienummers in zichtbare tekst of alt-teksten, geen onbewezen claims zoals "meest gekozen"). Feiten, prijzen en voorbehouden zijn niet veranderd. Juridische passages zijn alleen taalkundig aangepast: de betekenis en de voorbehouden zijn gelijk gebleven.
- **Open Graph-afbeelding:** nieuw, 1200×630 `.jpg` (± 100 KB), samengesteld uit echte schermafbeeldingen van de app. De oude `.png` (549 KB) is weg.
- **Snelheid:** lettertypen als gesubset `.woff2` (1,7 MB naar 210 KB), verkleinde CSS en JS (zonder `@import`-keten), `srcset`/`sizes` op alle foto's, `fetchpriority` op de hero-afbeeldingen, `defer` op het script, minder beweging bij `prefers-reduced-motion`.
- **SEO:** canonical, `og:`- en `twitter:`-tags met absolute adressen, JSON-LD (Organization, WebSite, WebPage; zonder adres, KvK, prijzen of reviews), `sitemap.xml` en `robots.txt`.
- **Toegankelijkheid:** meer contrast (status-info en de hulp-badge in het dashboard), tabs bij de Draaibank "voor/na" knoppen krijgen `role="tab"`, `aria-label` op het tablist.
- **Opgeruimd:** ongebruikte foto's en renders, de ongebruikte Merkhandboek-PDF (bevatte merk- en productnamen) en de `.ttf`-lettertypen zijn verwijderd. Het `Productblad`-PDF is niet aangepast.
- Het formulier en de rekenmodule gebruiken weer dezelfde optienamen (waardes in `prijzen-contact.html` en `main.js` zijn gelijkgetrokken).

### v2.8.1

- **Docent Dashboard:** vier schermafbeeldingen van de huidige Docent-app (donker thema, 16:10): overzicht brillen, training kiezen en starten, melding van de bril, en koppelen via USB-C. Elk scherm in 800 en 1600 px breed (`.webp`, kwaliteit 90) met `srcset`/`sizes`. Het oude PIN-koppelplaatje is vervangen: koppelen gaat via een USB-C-kabel, de PIN is alleen een noodoptie. De knoppen en bijschriften op `docentapp-tablet.html` zijn daarop aangepast.
- **Elektrotechniek VR:** de vier beelden (veiligheidscheck, chaos-kast, meterkast, klemmen) zijn vervangen door scherpere schermafbeeldingen uit de huidige app (16:9, 960 en 1920 px breed, `.webp`, kwaliteit 82, met `srcset`). Nieuw: close-up van de kWh-meter als tweede beeld bij oefening 2.
- **Draaibank VR:** alt-teksten van de afbeeldingen zijn neutraal gemaakt, zonder versienummer.
- Foto's in de hero, de VR-kar en de docenttablet-productfoto's, en de Open Graph-afbeelding zijn niet gewijzigd.
- Een kleine hulpfunctie in `assets/js/main.js` zet bij het wisselen van beeld ook de bijbehorende `srcset`.

### v2.8.0

- **Elektrotechniek VR** beschrijft de huidige app: drie doe-oefeningen aan de groepenkast, een toets, korte optionele theorie en een resultatenoverzicht. Nieuwe `.webp`-beelden (veiligheidscheck, chaos-kast, meterkast, klemmen). Geen bevoegdheid, geen VOP/VP/IV-aanwijzing, geen certificaat.
- **Docent Dashboard:** de docent ziet en bestuurt alle brillen. Koppelen eenmalig via een USB-C-kabel, daarna draadloos. De docent-PIN is alleen een noodoptie. Geen leerlingnamen; lesgegevens lokaal. Hotspot van de tablet met 5G tot ongeveer 10 brillen, daarboven een eigen router. Schoolnetwerk alleen via VLAN. Verbinding niet versleuteld.
- **Draaibank VR, voorpagina en overzicht** sluiten daarop aan. Draaibank VR vervangt geen praktijkinstructie, toezicht of machinekeuring.
- Nieuwe pagina **`privacy.html`**, gelinkt in elke footer. Footer toont KvK-nummer, vestigingsadres en btw-nummer met de placeholder `volgt` (`<!-- TODO bedrijfsgegevens -->`).
- Prijzen ongewijzigd: € 10.000, € 15.000, € 25.000 en + € 5.000 per extra standaard-VR-app, allemaal excl. btw.
