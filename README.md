# osint

## OPSEC und Planung

- Tactics, Techniques, and Procedures (TTPs)
  - Taktiken: übergeordnete Ziele
  - Techniken: konkrete Methode zum Erreichen des Ziels
  - Vorgehensweise (Prozeduren): Umsetzung der Techniken in der Praxis
- OPSEC-Workflow
  1. Identifizierung der kritischen Informationen: Identifizierung, Klassifizierung, Need-to-know-Prinzip
  2. Identifizierung der Antagonisten
  3. Identifizierung möglicher Schwachstellen: Risikobewertung, Priorisierung und Eintrittswahrscheinlichkeit
  4. Risikobewertung: Risikomanagement, Umgang mit Risiko, spezilisierte Dienstleister -> Verlagerung des Risikos
  5. Gegenmaßnahmen: präventiv, detektierend, reaktiv
- Sock Puppet: Rechercheaccount
- Intelligence Cycle
  1. Planung
  2. Sammlung
  3. Verarbeitung
  4. Analyse
  5. Verbreitung
  6. Feedback

| Name | Link | Bemerkung |
| --- | --- | --- |
| **Betriebssysteme** |
| Tails | https://tails.net |
| Qubes OS | https://www.qubes-os.org | Isolation durch Virtualisierung: Ausführen von Anwendungen in abgeschottette Umgebungen |
| |
| **Virtualisierung** |
| VirtualBox | https://www.virtualbox.org |
| UTM | https://mac.getutm.app | Virtualisierung mit Apple Silicon Chips |
| Docker | https://www.docker.com |
| Apple Container | https://github.com/apple/container |
| Kasm Workspaces | https://kasm.com | Cloud-Anbieter: Virtualisierung von Betriebssystemen und Anwendungen |
| Windows 365 | https://www.windows365.com | Cloud-Anbieter |
| |
| **VPNs** |
| Hide.me | https://hide.me |
| **Proxys** |
| Hide.me | https://hide.me/en/proxy |
| |
| **Overlay-Netzwerke** |
| Tor | https://www.torproject.org |
| IP-Lookup (Tor-Knoten) | https://metrics.torproject.org/exonerator.html |
| Linkverzeichnisse (Tor) | https://tor.link | Finden von Hidden Services im Tor-Netzwerk |
| Onion-Services (Tor) | https://ahmia.fi, https://onionengine.io | Tor-Suchmaschinen für .onion-Adressen
| OnionShare (Tor) | https://onionshare.org | Dateien verschicken und Ordner teilen über Tor-Netzwerk
| I2P (Invisible Internet Project) | https://i2p.net/en | Alternatives Overlay-Netzwerk zu Tor |
| Hyphanet | https://www.hyphanet.org | Alternatives Overlay-Netzwerk zu Tor |
| |
| **In-Browser-Lösungen** |
| Browserling | https://www.browserling.com | Virtuelle Umgebung mit unterschiedlichen Betriebssystemen und Browsern |
| sockpuppet.io | https://www.sockpuppet.io | Kommerzielle Variante: vorkonfigurierte Identitäten, Standorten und Betriebssystemen |
| ANONAAS | https://anonaas.ch | Alternative kommerzielle Variante |
| |
| **Browser** |
| Brave | https://brave.com | Fokus auf Privatsphäre und Sicherheit, *Brave Shields* blockiert Werbung, Tracking, Fingerprinting und Drittanbieter-Cookies, neues Fenster mit Verbindung über Tor möglich (weniger Sicherheit als mit Tor-Browser) |
| Mullvad | https://mullvad.net | Ziel: Kombination von Tor und VPN, Fokus auf Datenschutz und Privatsphäre, Anti-Fingerprinting-Techniken, keine Erfassung von Nutzerdaten, personalisierter Werbung oder Telemetrie |
| |
| **KI-Browser** |
| Browser Operator | https://browseroperator.io | Fokus auf Datenschutz und Privatsphäre, Integration von KI-Agenten |
| Orion | https://orionbrowser.com | Nur für MacOS, Nutzung von *Quick Searches*: Suchanfrage konfigurierbar über Lesezeichen-Schlüsselwörter |
| Comet | https://www.perplexity.ai/comet | Fokus auf KI-Assistent und autonome Agenten |
| |
| **Plug-ins** |
| Blur | https://addons.mozilla.org/en-US/firefox/addon/blur-image-and-video | Weichzeichnen von Bilddateien auf Webseiten |
| Copyfish | https://addons.mozilla.org/en-US/firefox/addon/copyfish-ocr-software | Erkennung von Textzeichen aus Bildern und Videos, integrierte Quicklinks zu DeepL und Google Translate |
| Instant Data Scraper | https://chromewebstore.google.com/detail/instant-data-scraper/ofaokhiedipichpaobibbnahnkdoiiah | Erfassung von Daten auf mehreren Seiten, Export als CSV/XLSV-Datei |
| Easy Scraper | https://easyscraper.com | Ähnlich wie *Instant Data Scraper*, Zusatzfunktion: Übergabe von URLs im CSV-Format |
| GoFullPage | https://gofullpage.com | Erstellung von Screenshots ganzer Webseiten |
| Wayback Machine | https://addons.mozilla.org/en-US/firefox/addon/wayback-machine_new |

### Best Practices

- Maskierung von Emailadressen mit Email-Proxys oder Maskierungsdienste wie [SimpleLogin](https://simplelogin.io) (selbst hosten möglich) oder [Firefox Relay](https://relay.firefox.com)
- Passwörter: lange Passwörter statt komplexe Zeichenkombinationen, keine Variation desselben Passworts, Sicherheitsfragen wie Passwörter behandeln
- Nutzung von Passwortmanagern wie [Bitwarden](https://bitwarden.com), [KeyPassXC](https://keepassxc.org), iCloud-Schlüsselbund oder [Proton Pass](https://proton.me/pass]
- Passkeys
- Multi-Faktor-Auhentifizierung (MFA): 4 Faktoren der Verifizierung der Identität (Wissen, Besitz, Inhärenz, Ort), Hardware-Token (physisches Gerät wie [Yubi Key](https://www.yubico.com)) oder Authentifizierungsapp (Softtoken) wie [Ente Auth](https://ente.com/auth); Achtung vor MFA-Fatigue!
- Regelmäßige Updates
- Least Privilege: Preisgeben von unbedingt notwenigen personenbezogen Daten (Kamera, Mikrofon, Standort und Kontakte)
- Verschlüsselung: von Festplatten ([VeraCrypt](https://veracrypt.io)) oder Dateien/Dateinamen ([Cryptomator](https://cryptomator.org))
- Backups nach 3-2-1-Regel: 3 Kopien auf 2 unterschiedlichen Medien + 1 Sicherung an einem anderen Ort

### ADAPT-Framework für OSINT-Tools

- A - Assess Mission: Einsatzgebiet sowie rechtliche und technische Vorgaben
- D - Discover Alignmen: Vergleich mehrerer Werkzeuge (Funktionen, Ergebnisse, Kosten, etc.)
- A - Analyse Vendors: Prüfung der Entwickler und ihren Bezug auf Ethik und Sicherheit; Umgang mit Daten, Protokollen und Compliance-Anforderungen
- P - Procure Strategically: Testläufe in eigener Umgebung
- T - Track Metrics: Dokumentation tatsächlich genutzter Funktionen

### Weitere Tipps

1.  Öffnen von verdächtigen Webseiten mit [urlscan.io](https://urlscan.io)
2.  Verdächtige Anhänge wie Office-Dokumente oder PDFs: [Dangerzone](https://dangerzone.rocks)
3.  Live-Systeme

### Sonstiges

- Abspeichern von Webseiten: [HTTrack](https://www.httrack.com), [SingleFile](https://www.getsinglefile.com) oder mit `wget`:

```
wget [option]... [URL]
      --wait=2 --limitrate=20K --no-clubber
      --recursive --level=5 --no-parent --domains example.com
      --page-requisites --convert-links --adjust-extension
      --user-agent=Mozilla -e robots=off
```
- Download von Dateien: [JDownloader](https://jdownloader.org), Download Shuttle, [Cyberduck](https://cyberduck.io), und [FileZilla](https://filezilla-project.org)

## Sammlung

### Suchamschinen

| Name | Link | Bemerkung |
| --- | --- | --- |
| **Google** |
| Google Dorks in der Exploit Database | https://www.exploit-db.com/google-hacking-database |
| Erweiterte Suche von Google | https://www.google.com/advanced_search |
| |
| **Andere** |
| Yandex | https://www.yandex.com |
| Baidu | https://www.baidu.com |
| Wolfram Alpha | https://wolframalpha.com |
| Startpage | https://www.startpage.com | Proxy zwischen Google/Bing und Nutzer, Fokus auf Privatsphäre |
| DuckDuckGo | https://duckduckgo.com | Nützlich: https://duckduckgo.com/bangs wie `!yt`, `!w`, `!git` oder `!heise` |
| Qwant | https://www.qwant.com | Eigener Index, Ergänzung durch Bing |
| Brave Search | https://search.brave.com | Eigener Index, keine Profilbildung |
| Swisscows | https://swisscows.com | Keine Profilbidlung, keine Suchhistorie, Werbeanzeigen nur auf Basis von Suchanfragen |
| Mojeek | https://www.mojeek.com | Eigener Index, kein Tracking |
| Carrot² | https://search.carrot2.org/#/search/web | Metasuchmaschine mit thematischem Clsutering |
| eTools.ch | https://www.etools.ch | Bestmögliche Ergebnisse, maximaler Datenschutz |
| |
| **Gerichtsentscheidungen** |
| Justizportal des Bundes und der Länder | https://justiz.de/onlinedienste/rechtsprechung/index.php |
| OpenJur | https://openjur.de |
| judyrecords | https://judyrecords.com | US-Gerichtsentscheidungen |
| |
| **Akademische Suchmaschinen** |
| Google Scholar | https://scholar.google.com |
| arXiv | https://arxiv.org | Zugang zu vielen Preprints |
| Karlsruher Virtuellen Katalog (KVK) | https://kvk.bibliothek.kit.edu |
| |
| **KI-Suchmöglichkeiten** |
| ChatGPT | https://www.chatgpt.com |
| Perplexity | https://www.perplexity.ai |
| Mistral Chat | https://chat.mistral.ai |
| Claude.ai | https://claude.ai |
| Proton Lumo | https://lumo.proton.me |

#### Sonstiges
- Google-Suche mit Unified Data Model (UDM)-Parameter steuern (z.B. `https://www.google.com/search?q=nature&udm=2`), offiziell nicht dokumentiert

| Parameter | Bedeutung |
| --- | --- |
| `udm=2` | Bildersuche |
| `udm=7` | Videos |
| `udm=12` | News |
| `udm=14` | Web-Modus |
| `udm=18` | Foren |
| `udm=28` | Shopping |
| `udm=37` | Produktinfos |
| `udm=48` | Exakte Treffer |
| `udm=50` | KI-Modus |
| `udm=56` | Minimalistische Version von `udm=14` |

### Inverse Bildersuche

| Name | Link | Bemerkung |
| --- | --- | --- |
| Google Images | https://images.google.com |
| Bing | https://www.bing.com/visualsearch |
| Yandex | https://yandex.com/images |
| TinEye | https://www.tineye.com |
| Stolen Camera Finder | https://www.stolencamerafinder.com |
| Global Brand Database | https://branddb.wipo.int/en/similarlogo |
| PimEyes | https://pimeyes.com/en |

### Personen

| Name | Link | Bermerkung |
| --- | --- | --- |
| **Namen** |
| FamilySearch | https://www.familysearch.org | API zu finden unter: https://developers.familysearch.org |
| Ancestry | https://www.ancestry.com |
| Forebears | https://forebears.io | Globale Heatmap über Häufigkeit von Namen |
| |
| **Personensuchmaschinen** |
| Webmii | https://webmii.com | Ergebnisse unterscheiden sich von Suche zu Suche |
| NAMINT | https://seintpl.github.io/NAMINT | Permutationen von Vor-/Zwischen-/Nachnamen für die Suche von Benutzernamen und Email-Adressen |
| IDCrawl | https://www.idcrawl.com |
| IntelTechniques | https://inteltechniques.com/tools/Name.html | Tool-Sammlung |
| IntelligenceX | https://intelx.io/tools?tab=person | Tool-Sammlung |
| |
| **Biometrie** | |
| PimEyes | https://pimeyes.com |
| FaceCheck.ID | https://facecheck.id |
| FaceSeek | https://www.faceseek.online |
| Search4faces | https://search4faces.com |
| Face API | https://azure.microsoft.com/en-us/pricing/details/cognitive-services/face-api | Kostenpflichtig |
| Face++ | https://www.faceplusplus.com |
| |
| **Foto-Management** | |
| digiKam | https://digikam.org |

#### Telefonnummer

| Name | Link | Bermerkung |
| --- | --- | --- |
| **Telefonbücher** | |
| DasTelefonbuch | https://www.dastelefonbuch.de |
| Das Örtliche | https://www.dasoertliche.de |
| search.ch | https://search.ch/tel | Schweiz |
| Herold-Personensuche | https://www.herold.at/telefonbuch | Österreich |
| |
| **Rufnummerabfrage** | |
| Sync.me | https://sync.me |
| TrueCaller | https://www.truecaller.com |
| Numberbox | https://numberbox.app |
| Tellows | https://www.tellows.de |
| Clever Dialer | https://www.cleverdialer.de |
| Epieos | https://epieos.com |

#### Email-Adresse

| Name | Link |
| --- | --- |
| **Email-Adresse** | |
| EXPERTE.de | https://www.experte.de/email-finder, https://www.experte.de/email-pruefen |
| Mailmeteor | https://mailmeteor.com/email-checker |
| Email Hippo | https://tools.emailhippo.com |
| NeverBounce | https://www.neverbounce.com |
| ZeroBounce | https://www.zerobounce.net |
| Email Format | https://www.email-format.com/ |
| GHunt | https://github.com/mxrch/GHunt |
| Epieos | https://epieos.com |
| Protonmail | https://api.protonmail.ch/pks/lookup?op=index&search=<email_address> |

#### Leaks

| Name | Link |
| --- | --- |
| **Leaks** | |
| LeakedPa****rd | https://leakedpassword.com |
| Have I Been Pwned | https://haveibeenpwned.com |
| BreachDirectory | https://breachdirectory.org |

### Orte

| Name | Link | Bemerkung |
| --- | --- | --- |
| **Kartendienste** | |
| what3words | https://what3words.com |
| Google Maps | https://www.google.com/maps |
| Bing Maps | https://www.bing.com/maps |
| Yandex Maps | https://yandex.com/maps |
| DuckDuckGo Maps | https://duckduckgo.com/?t=h_&iaxm=maps&q=<keyword\>
| Wikimapia | https://wikimapia.org |
| OpenStreetMap (OSM) | https://www.openstreetmap.org |
| MetaGer Maps | https://maps.metager.de | Basiert auf OSM |
| **Open Infrastructure Map** |
| Open Infrastructure Map | https://openinframap.org | Basiert auf OSM |
| |
| **Öffentliche Karten** |
| Geoportal | https://www.geoportal.de | Deutschland
| GEOLAND | https://geoland.at | Österreich |
| basemap.at | https://basemap.at | Österreich |
| Karte des Bundesamtes für Eich- und Vermessungswesen | https://maps.bev.gv.at | Österreich |
| Geoportal der Schweizer Bundesverwaltung | https://map.geo.admin.ch | Schweiz |
| INSPIRE-Geoportal | https://data.europa.eu | Europa |
| |
| **Ground-Level** |
| Google Street View | | Hohe globale Abdeckung, interessant auch [all text in nyc](https://alltext.nyc): mit OCR ermittelte Texte aus Bildmaterial von Google Street View für New York City |
| Apple Look Around | | Primär für urbane Gebiete, Alternative für Nicht-Apple-Nutzer: https://lookmap.skzk.dev |
| Yandex Panoramas/Mirrors | | Russland und Osteuropa
| Bing Streetside | | Regional eingeschränkter als Google Street View |
| Mapillary | https://mapillary.com/app | 
| KartaView | https://kartaview.org/map | Fokus auf Asien |
| |
| **Luft- und Drohnenbilder** |
| OpenAerialMap | https://imagery.hotosm.org/browse |
| SkyPixel | https://www.skypixel.com |
| Geoportal | https://www.geoportal.de/map.html |
| Luftbild vom Bundesamt für Eich- und Vermessungswesen | https://www.bev.gv.at/Services/Produkte/Luftbildprodukte/Luftbild.html |
| Geoportal für Frankfurt | https://geoportal.frankfurt.de/karte |
| |
| **Satellitenbilder** |
| Copernicus Browser | https://browser.dataspace.copernicus.eu |
| USGS EarthExplorer | https://earthexplorer.usgs.gov |
| NASA Worldview | https://worldview.earthdata.nasa.gov |
| NASA FIRMS | https://firms.modaps.eosdis.nasa.gov/map | Karten mit potentiellen Bränden |
| Google Earth | https://earth.google.com |
| Earth Copilot | https://github.com/microsoft/Earth-Copilot | KI-basierte Open-Source-Anwendung zur interaktiven Suche mit Satellitenbildern |
| 3D-Satellitentracker | https://app.keeptrack.space |
| |
| **Webcams** |
| WorldCam | https://worldcam.eu/map |
| Shodan | https://www.shodan.io | Webcams von Internetgeräten in Echtzeit |
| Windy.com | https://www.windy.com/p:cams |
| |
| **Immobilien** |
| ImmoScout24 | https://www.immobilienscout24.de/immobilienpreise | Interaktive Karte, Details zu Miet-/Kaufpreisen, Demografie und Marktentwicklung zu Deutschland |
| Mapio.net | https://mapio.net | Internationale Suchmaschine für Immobilienanzeigen |
| GeoMap | https://app.geomap.immo | Auch Details zur Kaufkraft, Kriminalitätsstatistiken, Hochwassergefahren, Lärmkarten |
| |
| **Kartentools** |
| Google Earth | | Kombination aus (historischen) Satellitenbildern, Luftbildern, Geodaten, 3D-Modelle, Material von Google Street View und nutzergenerierte Fotos |
| Live Universal Awareness Map (Liveuamap) | https://liveuamap.com | Interaktive Karte mit georeferenzierten Informationen zu globalen Konflikten, Krisen und andere sicherheitsrelevante Ereignisse |
| MapChecking | https://mapchecking.com | Schätzung von Menschen auf einem Platz |
| TravelTime | https://app.traveltime.com | Visualisierung von Kartenbereichen innerhalb eines bestimmten Zeitraumes mit unterschiedlichen Fortbewegungsmitteln |
| GPX Studio | https://gpx.studio.de | Tool zum Bearbeiten, Visualisieren und Analysieren von GPX-Daten (GPS-Tracks) mit Routen, Höhenprofile und Geschwindigkeiten |
| PeakFinder | https://www.peakfinder.com | Generierung von 360°-Panoramaansichten der umliegenden Berggipfel eines beliebigen Standpunktes |
| Overpass Turbo | https://overpass-turbo.eu |
| Bellingcat OpenStreetMap Search | https://osm-search.bellingcat.com |
| SPOT | https://www.findthatspot.io |

### Verkehrsmitteln

#### Land

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Landfahrzeuge** |
| CarNet.ai | https://carnet.ai |
| Mobile.de | https://www.mobile.de |
| |
| **Kennzeichen** |
| Deutsche Kennzeichen | https://www.kba.de/DE/Service/Kennzeichen/Functions/kennzeichen.html |
| Geoportal.de | https://www.geoportal.de/view/E787B741-BABE-4211-A532-4FC0CDF1D9BD |
| Autokennzeichen.de | https://autokennzeichen.de | Auch mit Sonderkennzeichen |
| Autokennzeichen.de (internationale Kennzeichen) | https://autokennzeichen.de/internationale-autokennzeichen |
| €uroplates | https://www.europlates.eu | Sammlung von Kennzeichenfotos |
| License Plates of the World | http://www.worldlicenseplates.com | Umfangreiche Datenbank zu Kennzeichen |
| PlatesMania | https://platesmania.com |
| PlatesMania Autoverzeichnis | https://platemania.com/avto | Fotos zu unterschiedlichen Automarken |
| PlatesMania Transportunternehmen | https://platemania.com/transcompany | Fotos zu Spediteuren |
| Autogespot | https://www.autogespot.com | Spezialisierung auf Luxus-/Sportfahrzeuge, Fotos von exklusiven Fahrzeugen |
| |
| **Vehicle Identification Number** |
| VINCheck | https://www.nicb.org/vincheck | Auskunft über Diebstahl oder Totalschaden |
| VIN-Decoder | https://vpic.nhtsa.dot.gov/decoder | Informationen über Hersteller, Modell, Baujahr, spezifische Ausstattungsmerkmale, Motorvarianten und Produktionsstandort |
| |
| **ÖPNV** |
| TRAVIC | https://travic.app | Aktuelle Verkehrsgeschehen auf einer interaktiven Karte |
| geOps | https://mobility.portal.geops.io | Welteweite Live-Positionen von ÖPNV |
| |
| **Züge** |
| Datenbank Triebfahrzeuge | https://www.revisionsdaten.de/tfzdatenbank/index.php |
| OpenRailwayMap | https://www.openrailwaymap.org | Detaillierte Abbildung des weltweiten Bahnstreckennetz |
| zugfinder.net | https://www.zugfinder.net | Echtzeit-Verfolgung von Zügen, historische Zugläufe und detaillierte Informationen zu einzelnen Zügen |
| | https://bahn.expert | Fahrplandaten, Statistiken, Streckenanalysen |
| Trainspottingmaps.com | https://www.trainspotting-maps.com |
| Drehscheibe Online | 

#### Wasser

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Wasserfahrzeuge** |
| Equasis | https://www.equasis.org | Register für Schiffsdaten |
| MarineTraffic | https://marinetraffic.com | Echtzeit-Karte, historische Routen, Hafenstatistiken |
| VesselFinder | https://www.vesselfinder.com | Alternative zu MarineTraffic |
| Crew-Data | https://crewdata.com | Besatzungsinformationen |
| Cerulean | https://cerulean.skytruth.org | Erkennung von Schiffsemissionen, Ölverschmutzungen, verdächtige Aktivitäten |


#### Luft

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Flughäfen** |
| Airport Codes | https://airportcodes.aero | Weltweiter Katalog gängiger Flughafencodes, Übersicht zu internationalen Verkehrflughäfen |
| Airports | https://www.airportprofile.com | Informationen zu Flughäfen, Standortdaten und Codes |
| openairportmap.com | https://www.openairportmap.org | Interaktive Karte mit Flughäfen |
| OurAirPorts | https://ourairports.com | Suchen von Flughäfen nach Land, Region, Code sowie Zusatzinformationen wie Ansprechpartner oder Frequenzen |
| |
| **Flugzeuge** |
| FlightRadar24 | https://www.flightradar24.com | Karte mit Live-Daten zu Flugrouten, Abflugzeiten, Flugzeugkennzeichen |
| FlightAware | https://www.flightaware.com |
| ADS-B Exchange | https://globe.adsbexchange.com | Militärische Flugzeuge, Drohnen, verschleierte Flüge |
| RadarBox | https://www.radarbox.com | 
| OpenSky Network | https://map.opensky-network.org | Leistungsfähige Plattform für Luftverkehr-OSINT, Echtzeit-Tracking, Filteroptionen, Wetterintegration, technische Metadaten |
| AviationDB | https://aviationdb.com | Detaillierte Informationen zu Flugzeugeigentümern, Registrierungshistorien, technische Spezifikationen und Betreiberstrukturen |
| |
| **Flugzeug-Webcams, Social Media, Spotter-Foren** |
| Jetphotos | https://www.jetphotos.com | Umfangreiche Bildarchive |
| Planespotters.net | https://www.planespotters.net/photos | Filter nach Kennung, Airline, Flugzeugmodell, Land, verwendete Kamera |
| Airport-data.com | https://airport-data.com | Online-Datenbank für Luftfahrtinformationen mit weltweiter Abdeckung über Flugzeugdaten, Registrierungsnummer, Seriennummer, Typ, Betreiber, Besitzerhistorie |
| |
| **Glider-Tracking** |
| Glidertracker | https://glidertracker.de | Erfassung von Segelflugzeugen in Echtzeit |
| Gliderradar | https://www.gliderradar.com | Alternative |
| |
| **Drohnen-Remote-ID** |
| Dronetag | https://dronetag.app | Bewegung, Registrierung und Betreiber von Drohnen |

#### Notizen

- VIN: Vehicle Identification Number oder auch
- FIN: Fahrgestell- oder Fahrzeugidentifikationsnummer, 17-stellige Seriennummer und eindeutige Zuweisung für jedes Fahrzeug
  - Enthält Informationen über Hersteller, Modell, Baujahr, spezifische Ausstattungsmerkmale und Produktionsstandort
- Züge besitzen nationale Baureihennummer
  - Triebfahrzeuge (Lokomotiven und Triebwagen) haben eigene Baureihen
  - Wagen (Reisezug- und Güterwagen) separat klassifiziert
- UIC-Kennzeichnung (Internationale Eisenbahnunion): zwölf Ziffern zur eindeutigen Identifikation von Schienenfahrzeugen europaweit
  - Triebfahrzeuge und (alle) Wagen verfügen über eine eindeutige Kennziffer
  - Informationen über Code für Austauschverfahren, Ländercode, Gattungskennzahlen, Ordnungsnummer und Prüfziffer
- MMSI (Maritime Mobile Service Identity): eindeutige, neunstellige Schiffskennung
  - Ersten drei Ziffern MID (Maritime Identification Digits): Land der Registrierung
  - Kann sich ändern bei Flaggenwechsel oder Ersetzung der Kommunikationsausrüstung
- IMO (Internation Maritime Organization Nummer: Dauerhaft mit Schiff verbunden
  - Präfix IMO sowie siebenstellige Zahl
- Tail Number oder Registrierungsnummer: Kfz-Kennzeichen für zivile Flugzeuge
  - Veränderbar bei Besitz- oder Länderwechsel
- ICAO (International Civil Aviation Organization) Adresse: einmalig zugewiesener Hexadezimalcode
- ADS-B (Automatic Dependent Surveillance Broadcast): Mode-S-Transpondern mit Positions- und Identifikationsdaten in Echtzeit

### SOCMINT

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Vorbereitung** |
| Nomad Atlas | https://atlas.nomic.ai/data/hivemind | Datensätze zu sozialen Netzwerken |
| Fake Name Generator | https:/de.fakenamegenerator.com/genrandom-gr-gr.php | Zusammenstellung einer zufälligen Identität |
| FauxID | https://fauxid.com | Alternative zu Fake Name Generator mit umfangreichere Profildaten |
| This Person Does Not Exist | https://thispersondoesnotexist.com | Generiertes Profilbild |
| Generated Photos | https://generated.photos |
| Artbreeder | https://www.artbreeder.com |
| |
| **Usernames** |
| WhatsMyName | https://whatsmyname.app |
| Knowem | https://knowem.com.au |
| Namechk | https://namechk.com |
| Namecheck | https://www.namecheck.com |
| Instant Username Search | https://instantusername.com |
| IDCrawl | https://www.idcrawl.com/user-name-search |
| Sherlock | https://github.com/sherlock-project/sherlock | Automtisierte Suchläufe aus der Kommandozeile |
| Maigret | https://github.com/soxoj/maigret | Mächtiges Tool zur Username-Suche, Accountdetails, rekursive Suche |
| Blackbird | https://github.com/p1ngul1n0/blackbird | Username und E-Mail-Adressen, KI-Profiling-Modus |
| |
| **E-Mail** |
| Epieos | https://epieos.com |
| Holehe | https://github.com/megadose/holehe |
| HaveIBeenPwned | https://haveibeenpwned.com |

#### Facebook

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Profilidentifikation** |
| | https://haveibeenzuckered.com | Telefonnummer in Facebook-Leak |
| |
| **Passwort-Reset** |
| | https://www.facebook.com/login/identify |
| |
| **Facebook-URL-Suche** |
| Graph Tips | https://graph.tips |
| Who posted what? | https://whopostedwhat.com |
| |
| **Ads Library** |
| Ads Library | https://www.facebook.com/ads/library |

#### Instagram

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Benutzer-ID** |
| Comment Picker | https://commentpicker.com/instagram-user-id.php oder https://commentpicker.com/instagram-username.php | Erster Link: Ermittlung der Benutzer-ID, zweiter Link: Umwandlung der Benutzer-ID in Instagram-Benutzername |
| Skweezer Find Instagram User ID | https://skweezer.net/find-instagram-user-id |
| |
| **Story** |
| StorySaver | https://www.storysaver.net |
| |
| **Instagram-Recherchen** |
| Osintgram | https://github.com/Datalux/Osintgram |
| Instaloader | https://github.com/instaloader/instaloader |
| IG Follower Export Tool | https://chromewebstore.google.com/detail/ig-follower-export-tool-i/ncmdkkkbcmjiicgjfakjoigklahnnbih | Browser-Plug-in |

#### X (Twitter)

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| | https://x.com/search-advanced | Erweiterte Suche |
| OldTweetDeck | https://oldtweetdeck.net |
| Find Twitter ID | https://commentpicker.com/twitter.php |

#### TikTok

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Tools** |
| MaveKite | https://mavekite.com |
| TikTok Hashtag Analysis Toolset | https://github.com/bellingcat/tiktok-hashtag-analysis | Oder auch mit `pip`: `pip install tiktok-hashtag-analysis` |
| tiktoklive_monitor | https://github.com/PieterVanBoheemen/tiktoklive_monitor | Automatische Erkennung von Start von Streams und sofortige Aufzeichnung inkl. relevante Metadaten, Kommentare, Likes |
| |
| **Video-Download** |
| SnapTik | https://snaptik.app | Entfernt Wasserzeichen |
| SSSTik | https://ssstik.io |
| tik-spyder | https://github.com/estebanpdl/tik-spyder | Für thematische Recherchen: Suchen von passenden TikToks, Download per `yt-dlp`, Speichern der Daten in SQLite-Datenbank/Export per CSV |

#### Snapchat

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| SnapMap | https://map.snapchat.com |

#### BlueSky

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| | https://romiojoseph.github.io/blesky/advanced-search |
| | https://deck.blue |
| | https://skyfeed.app |
| | https://clearsky.app |

#### Mastodon

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| | mastodon.social |
| instances.social | https://instances.social |
| Fediverse Observer | https://fediverse.observer |
| Fediverse near me | https://umap.openstreetmap.fr/en/map/fediverse-near-me_828094 |
| **Tools** |
| OSoMe Mastodon Search | https://osome.iu.edu/tools/mastodon | Analyse von Beiträgen, Accounts, Hashtag-Metadatan und Instanzen |

#### Truth Social

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| | https://truthsocial.com/api/v1/accounts/lookup?acct<account_name> |
| |
| **Truthbrush** |
| Truthbrush | https://github.com/stanfordio/truthbrush |

#### BeReal

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| | https://bereal.com |

#### Messenger

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **WhatsApp** |
| WhatsThat | https://github.com/makrai/whatsthat | Analyse-Tool für Gruppenchat (Chrome-Erweiterung) |
| WA Watcher | https://watools.io | Überwachung von Online-Verhalten in Echtzeit (wann/wie lange online) mit Historie
| |
| **Signal** |
| Signal | https://signal.org/download |
| |
| **Telegram** |
| Fragment | https://fragment.com | Anonyme Rufnummer |
| | https://ton.org | Bezahlung mit Kryptowährung Toncoin (TON)

#### Video-Plattformen

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **YouTube** |
| YouTube Comment Search | https://addons.mozilla.org/de/firefox/addon/youtube-comment-search | Plug-in zum Durchsuchen von Kommentaren |
| YCS | https://addons.mozilla.org/de/firefox/addon/ycs oder https://chromewebstore.google.com/detail/ycs-youtube-comment-searc/pmfhcilikeembgbiadjiojgfgcfbcoaa | Größerer Funktionsumfang, komplexere Suche möglich |
| MW Metadata | https://mattw.io/youtube-metadata | Anzeigen von Vorschaubildern, exakter Veröffentlichungszeitpunkt, verwendeter Sprache, Video-ID, statistischen Kennzahlen (Aufrufe, Kommentare, Likes), geografischen Informationen, Livestreams, Archiven (gelöschte/private Videos), Kanalinformationen |
| yt-dlp | https://github.com/yt-dlp/yt-dlp |
| |
| **Twitch** |
| Twitchtracker | https://twitchtracker.com |
| Twitch Insights | https://twitchinsights.net |
| Streamcharts | https://streamcharts.com/tools/convert-username | Umwandlung von Channel-ID in Benutzername und umgekehrt |
| | https://www.twitchmetrics.net | Detaillierte Analyse zu Streams, Kanälen und Kategorien |
| | https://untwitch.com | Speichern von Streams |
| Twitch Recover | https://github.com/TwitchRecover/TwitchRecover | Aufspüren gelöschter Streams |
| Sully Gnome | https://sullygnome.com | Langzeittrends, Entwicklung von Communitys |
| Chatty | https://chatty.github.io | Auswertung von Twitch-Chats |
| | https://tools.2807.eu | Auswertung von Twitch-Daten | 
| | https://twitch-tools.rootonline.de |

#### Dating-Plattformen

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Tinder** |
| | https://tinder.com |
| |
| **Lovoo** |
| | https://www.lovoo.com |

#### Fitness-Apps

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Strava** |
| | https://strava.com |
| Strava Heatmap | https://www.strava.com/maps/global-heatmap |
| GPX Studio | https://gpx.studio | Erstellung von Fake Runs |
| GPXSee | https://www.gpxsee.org | Visualisierungstool |
| Folium | https://python-visualization.github.io/folium |

#### Gaming-Plattformen

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Steam** |
| | https://steamcommunity.com/search/users | Benutzersucher |
| | https://steamcommunity.com/search/groups | Gruppensuche |
| | https://steamcommunity.com/search/discussions | Diskussionsforumsuche |
| |
| **chess.com** |
| | https://www.chess.com/members/<username> |
| | https://api.chess.com/pub/player/<username> |
| | https://www.chess.com/friends | Suche nach Accounts |
| | https://phihag.de/chess-tools/chesscom-id | Umwandlung von ID in Nutzername |
| | https://www.chess.com/callback/user/games?userId=<ID> | Abfragen von Spielen zu einem Account |

#### GitHub

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Recherche** |
| OctoSuite | https://github.com/bellingcat/octosuite |

#### Business-Netzwerke

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **LinkedIn** |
| | https://www.linkedin.com/search/results/people/?keywords=<forename\>+<lastname\> | Allgemeine Namensuche |
| | https://www.linkedin.com/search/results/people/?firstName==<forename\>\&lastName==<lastname\> | Exakte Namenssuche; zusätzliche Filter &company=<company>, &title=<position> oder &school=<school> |
| | https://www.linkedin.com/school/<school-ID\>/alumni | Alumni-Recherche |
| | https://www.linkedin.com/groups/<group-ID\>/members | Gruppensuche |
| Lusha | https://www.lusha.com | Aktuelle Kontaktdaten wie E-Mail-Adressen und Telefonnummern von Unternehmen und Einzelpersonen |
| VoilaRobert | https://www.voilanorbert.com | Suche und Verifzierung von geschäftlichen E-Mail-Adressen |
| FindThatLead | https://findthatlead.com |
| |
| **XING** |
| | https://wwww.xing.com/people | Personensuche im Mitgliederverzeichnis |

#### Weitere soziale Netzwerke

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Vkontakte** (VK) |
| Search4faces | https://search4faces.com |
| 220vk.com | https://220vk.com | Rekonstruktion von Freundeslisten, Entwicklung und Historie eines Profils |
| VK.watch | https://vk.watch/en | Kostenpflichtiges Tool, erweiterte Analysefunktionen für VK-Profile |
| |
| **nebenan.de** |
| | https://www.nebenan.de |

#### Soziale Netzwerkanalyse

- Graphentheoretische Begriffe
  - Netzwerk
  - Knoten (Nodes)
  - Kanten (Edges)
- Metriken
  - Gewicht (Weight)
  - Zentralität (Centrality)
    - Gradzentralität (Degree Centrality)
    - Zwischenzentralität (Betweenness Centrality)
    - Nähezentralität (Closeness Centrality)
  - Cliqueanalyse (Cluster)
  - Dichte (Density)

| Name | Link | Bemerkungen |
| --- | --- | --- |
| Maltego | https://www.maltego.com | Professionelle Plattform, beachtlicher Funktionsumfang |
| Gephi | https://gephi.org | Visualisierung von großen Datenmengen |

#### Notizen

- Social Graph vs. Interest Graph
  - Verbreitung der Inhalte weniger an persönliche Beziehungen
  - Sondern an individuelle Interessen/Interaktionsverhalten, Relevanz bestimmter Themen, Hashtags oder Trends
  - Soziale Beziehungen weniger sichtbar

### WEBINT

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **IP-Adressen** |
| `ping` |
| `traceroute` |
| | https://ipinfo.io |
| | https://ip2proxy.com |
| Shodan | https://www.shodan.io | Auffinden von IoT-Geräten, nützliche Queries auch zu finden unter: https://github.com/MikelCalvo/ShodanCameraFinder |
| Censys | https://censys.io | Alternative zu Shodan |
| ZoomEye | https://www.zoomeye.ai | Alternative zu Shodan |
| |
| **Domains** |
| `dig` | | Beispiele: `dig google.de A`, `dig google.de NS` oder Reverse Look-up mit `dig -x 172.123.32.234` |
| `curl --head <URL>` |
| `whois <domain>` |
| hunter.io | https://hunter.io | Kostenpflichtiger Dienst, Extrahierung und Zuordnung von E-Mail-Adressen |
| theHarvester | https://github.com/laramies/theHarvester | Automatisierte Suche nach E-Mail-Adressen |
| |
| **HTTP(S)** |
| | https://wiki.selfhtml.org/wiki/HTTP/Statuscodes | HTTP-Statuscodes |
| |
| **Web-Technologien** |
| | https://htmlreference.io | Detaillierte Referenz der HTML-Elemente |
| | https://tools.myosint.training | Sammling OSINT-spezifischer Bookmarklets (JavaScript-Programme, gespeichert als Browser-Lesezeichen) |
| |
| **URLs** |
| unfurl | https://dfir.blog/unfurl |
| unshorten.it | https://unshorten.it | Entschlüsselung verkürzter URLs, Sichtbarmachen der Originaladresse |
| GrayhatWarfare Shortener Search | https://shorteners.grayhatwarfare.com/shorteners | Durchsucht URL-Shortener wie TinyURl oder bit.ly |
| Backlink Checker | https://ahrefs.com/backlink-checker | Umfangreiches SEO-Tool zur Untersuchung von Backlinks und Linkprofilen einer Domain/URL |

#### Recherche zu Webseiten

1. Domaininformationen
2. Infrastruktur/Technische Umsetzung
3. Inhaltsanalyse
4. Verbindungen/Verweise
5. Verhalten/Reputation

| Name | Link | Bemerkungen |
| --- | --- | --- |
| **Domains** |
| `nslookup` (Windows) oder `dig` (Linux/macOS) | | Zuordnung einer IP-Adresse zu einem Domainnamen |
| | https://searchdns.netcraft.com |
| Whoxy | https://whoxy.com |
| DNSTwist | https://dnstwist.it | Domainsuche mit potentiellen Tippfehlern (Typo-Squatting) inkl. Varianten |
| | https://urlscan.io | Analyse nicht indexierter/weniger bekannter Domains, Log-in notwendig |
| |
| **Netzwerkdaten** |
| Host.io | https://host.io | Umfangreiche Such-/Filtermöglichkeiten zu  IP-Adressen, Domains, Subdomains, Whois-/SSL-Daten |
| Digger.tools | https://digger.tools | Recherche von Domain-, IP- und Hosting-Informationen inkl. Reverse-DNS und Subdomain |
| DNSDumper | https://dnsdumpster.com | Visualisierung von DNS-Records, Hosts und Subdomains |
| Shodan | https://beta.shodan.io/domain/<domain\> |
| |
| **Zertifikate** |
| crt.sh | https://crt.sh | Öffentlich zugängliche Datenbank mit Einträgen der *Certificate Transparency*, Anzeigen von Zertifikaten für eine bestimmte Domain, ebenso wie Shodan und Digger.tools |
| CertStream | https://certstream.calidog.io | Auswertung von CT-Logs
| |
| **Technischer Fingerabdruck** |
| Netcraft | https://sitereport.netcraft.com | Übersicht eingesetzter Technologien (z.B. Serverbetriebssystem, Webservertyp, Hosting-Provider, ...)
| What CMS | https://whatcms.org | Auskunft über verwendete CMS |
| NerdyData | https://www.nerdydata.com/reports/new |
| |
| **Source Code** |
| PublicWWW | https://publicwww.com | Untersuchung von Webseiten-Quelltext
| Schema.org | https://validator.schema.org |
| |
| **Inhalte** |
| BuiltWith | https://builtwith.com |
| Favicon Hash Generator | https://favicon-hash.kmsec.uk |
| | https://tools.verify-emailaddress.io/Apps/Domain-Age-Checker | Überprüfung des Alters einer Domain |
| Carbon14 | https://github.com/Lazza/Carbon14 | Alternative wie oben mit Zeitstempel von Bildern |
| | https://openphish.com | Bereitstellung bekannter Phishing-Domains |
| FOCA | https://github.com/ElevenPaths/FOCA | Untersuchung von Metadatan in Dokumenten und Webseiten |
| |
| **Verhalten und Traffic** |
| VirusTotal | https://www.virustotal.com | Überprüfung von Dateien und URLs mit Antivirenprogrammen |
| Joe's Sandbox | http://joesandbox.com |
| Hybrid Analysis | https://www.hybrid-analysis.com |
| Ahrefs | https://ahrefs.com/traffic-checker | Analyse des Web-Traffic, monatlichen Besucherzahlen, Herkunftsländer der Besucher, wichtige Keywords |
| SE Ranking | https://seranking.com/website-traffic-checker.html | Alternative zu Ahrefs |

#### Webarchive

| Name | Link | Bemerkungen |
| --- | --- | --- |
| Wayback Machine | https://web.archive.org | Umfangreiches Archiv mit historischen Webseiten-Snapshots |
| Intelligence X (IntelX) | https://intelx.io | Betrachtung von historischen Webseiten mit Suchstring in Domain, Verlinkung oder Teil einer E-Mail-Adresse |

#### Drahtlose Netzwerke

| Name | Link | Bemerkungen |
| --- | --- | --- |
| Wigle.net | https://wigle.net | Interaktive Weltkarte von WLAN-Accesspoints, Mobilfunkmasten und Bluetooth-Geräten |

#### Web Scraping

| Name | Link | Bemerkungen |
| --- | --- | --- |
| Instant Data Scraper | https://chromewebstore.google.com/detail/instant-data-scraper/ofaokhiedipichpaobibbnahnkdoiiah |
| UI Vision | https://ui.vision | Kombination von Scraping mit Prozessautomatisierung und Unterstützung komplexer Benutzerinteraktionen |
| Webscraper.io | https://webscraper.io |

#### Notizen

- Technischer Fingerabdruck: Charakteristische Zusammenstellung von Merkmalen einer Webseite/Servers/Endgeräts
  - Erlaubt eindeutige Identifizierung oder starke Charakterisierung

## Notizen
