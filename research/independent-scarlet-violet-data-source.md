# Zweite Datenquelle: Scarlet/Violet-Spieldaten

Bei der weiteren Prüfung wurde ein zusätzlicher Datensatz gefunden:

- Repository: Scotts-Thoughts/pokemon-data
- Datei: `pokedex/scarlet_violet.js`
- Inhalt laut Projektbeschreibung: Pokémon-Arten und Formen, Typen, Entwicklungsfamilien sowie Level-up-, TM-, Zucht- und Tutor-Attacken.
- Die Projektbeschreibung sagt, dass die Daten für die jeweiligen Spiele gedacht sind und die Lernsets u. a. Transfer-, Vorentwicklungs- und Formwechsel-Attacken enthalten können.
- In der Datei sind Entwicklungsfamilien als Folge mit Methode und Parameter modelliert. Beispiel: Bulbasaur → Ivysaur (Level 16) → Venusaur (Level 32).

## Verwendung im Projekt

Diese Quelle ist eine unabhängige Gegenprüfung für die bisherige Kombination aus PokeAPI und Fortelle. Sie ist besonders wertvoll für:
- Entwicklungsfamilien samt konkreten Bedingungen,
- Plausibilitätsprüfung von Level-up- und TM-Attacken,
- Abgleich von Formen und Typen.

## Qualitätsgrenze

Die Quelle kennzeichnet die Lernset-Herkunft je Pokémon; im eingesehenen Bulbasaur-Beispiel steht dort `bulbapedia`. Sie ist daher eine zusätzliche Vergleichsquelle und nicht automatisch ein direkt aus dem Spiel extrahierter Primärdatensatz. Abweichungen zwischen Quellen müssen geprüft werden, statt sie ungeprüft zusammenzuführen.

## Nächster Prüfschritt

Die Datensätze werden zunächst für repräsentative Fälle gegeneinander gehalten: normale Entwicklungsreihe, Item-Entwicklung, Freundschaft/Tageszeit, verzweigte Entwicklung, Regionalform und Pokémon mit mehreren Formen. Erst nach diesem Abgleich werden die Daten automatisiert in den PDF-Generator übernommen.


## Android-Pokédex-Apps als zusätzliche Prüfhilfe (Recherche 27.11.2026)

Bei der Suche nach kostenlosen Android-Referenzen wurden folgende Kandidaten gefunden:

- **dataDex** (Google Play, Paket `com.talzz.datadex`): Deutsch verfügbar, laut Play-Store-Beschreibung mit Daten zu allen 1.025 Pokémon, Typen, Attacken und einer Funktion, die zeigt, welches Pokémon welche Attacken lernen kann. Offline nutzbar; Werbung und optionale In-App-Käufe. Die Beschreibung nennt Attacken über mehrere Spiele, aber die genaue Ausgabe von Level und Lernmethode für Karmesin/Purpur muss in der App selbst geprüft werden.
- **PokePedia – Pokédex** (Google Play, Paket `com.pascualgorrita.pokedex`): laut Beschreibung 1.025 Pokémon, Attacken, Items und Fähigkeiten; offline verfügbar. Die Beschreibung bestätigt nicht ausdrücklich die vollständige spielversionsbezogene Level-Lernliste.
- **CTA Dex** (Google Play, Paket `com.leleco.galariandex`): beschreibt vollständige Attackendatenbanken pro Spiel sowie Attackenlehrer und Entwicklungsbedingungen. Die Datenqualität muss stichprobenartig geprüft werden; eine Rezension berichtet von einzelnen falschen Attackenzuordnungen.
- **SimpleDex / Simple Pokédex 2**: nennt 1.025 Pokémon und deutsche Sprache, aber die Play-Store-Beschreibung belegt keine detaillierten Level-up-Lernlisten.

### Einordnung
Die App-Beschreibungen sind nur Hinweise auf mögliche Prüfhilfen, keine verlässlichen Datenexporte. Wir übernehmen keine App-Daten ungeprüft und kopieren keine geschützten App-Inhalte. Vorrang haben offene Datensätze und nachvollziehbare, spielbezogene Quellen. Die Apps können für manuelle Stichproben verwendet werden, insbesondere für Level-Attacken und Entwicklungsbedingungen.

### Store-Referenzen
- dataDex: https://play.google.com/store/apps/details?id=com.talzz.datadex
- PokePedia: https://play.google.com/store/apps/details?id=com.pascualgorrita.pokedex
- CTA Dex: https://play.google.com/store/apps/details?id=com.leleco.galariandex
- SimpleDex: https://play.google.com/store/apps/details?id=in.timemac.dev.simplepokedex2


## Pokémon Database (pokemondb.net) als Referenzquelle

Geprüfte Beispielseite: https://pokemondb.net/pokedex/meowscarada

Die Seite ist für unser Projekt besonders nützlich, weil sie die Daten nicht nur national, sondern ausdrücklich nach Spielgeneration und Lernmethode aufschlüsselt.

Am Beispiel Meowscarada (Nationaldex 0908) sind auf der Website sichtbar:
- Typ Pflanze/Unlicht und Nationaldexnummer 0908.
- Entwicklungsreihe Felori → Feliospa (Level 16) → Maskagato (Level 36).
- Level-Attacken für Karmesin/Purpur mit exaktem Level, Attackentyp und Kategorie.
- Separater Abschnitt für Attacken bei Entwicklung (Blumentrick).
- Separater Abschnitt für Attacken-Erinnerung.
- Separater Abschnitt für Zuchtattacken.
- Separater Abschnitt für TM-Attacken.

Damit deckt Pokémon Database genau mehrere bislang offene Felder unseres Datenblatts ab. Die Website ist englischsprachig; die deutschen Namen können über unsere deutsche Namensquelle ergänzt werden. Für jede Attacke müssen wir die Scarlet/Violet-Ansicht wählen und dürfen nicht versehentlich Daten aus Legends: Z-A übernehmen.

### Verwendung und Grenzen
- Pokémon Database wird als strukturierte Referenz und Gegenprüfung für Karmesin/Purpur verwendet.
- Der Beispielabruf belegt die Darstellung der Daten für Meowscarada; die Vollständigkeit aller 1025 Einträge und Formen muss separat geprüft werden.
- Wir übernehmen keine unkontrollierten Massenkopien der Website. Die Daten werden mit offenen Datenquellen abgeglichen und nur im Rahmen zulässiger Nutzung verwendet.
- Bei Abweichungen hat die ausdrücklich spielbezogene Scarlet/Violet-Lernliste Vorrang vor allgemeinen oder spielübergreifenden Angaben.

### Geprüfte Links
- Meowscarada: https://pokemondb.net/pokedex/meowscarada
- Generation-9-Lernset: https://pokemondb.net/pokedex/meowscarada/moves/9


## Hauptquelle festgelegt: Pokémon Database

Auf Grundlage der Nutzerentscheidung ist Pokémon Database (pokemondb.net) ab jetzt die primäre Referenz für die Pokémon-Einzelprofile. Nicht nur die Beispielseite Meowscarada, sondern die National-Pokédex-Übersicht führt ausdrücklich alle 1.025 Pokémon der Generation 9 auf:
https://pokemondb.net/pokedex/national

Die Einzelprofile enthalten strukturierte Abschnitte zu:
- Nationaldexnummer, Typ(en) und Sprachvarianten einschließlich Deutsch,
- Entwicklungsreihe und Levelbedingungen,
- Scarlet/Violet-Level-Attacken mit Level, Typ und Kategorie,
- Attacken bei Entwicklung,
- Erinnerungsattacken,
- Zuchtattacken,
- TM-Attacken.

Für Meowscarada wurde die Scarlet/Violet-Tabelle direkt geprüft. Die Seite enthält außerdem separate Tabs/Abschnitte für andere Spiele; beim Erfassen muss deshalb stets explizit der Scarlet/Violet-Abschnitt verwendet werden.

### Verbindliche Arbeitsregel
1. Pokémon Database ist die erste Anlaufstelle für die Profil- und Attackendaten.
2. Bei unklaren Formen, Sonderentwicklungen, abweichenden Lernmethoden oder fehlenden Angaben wird die zugehörige Detailseite und ggf. eine weitere verlinkte Referenz geöffnet.
3. PokeAPI, Fortelle und weitere Quellen dienen zur Gegenprüfung und zum Ergänzen fehlender deutscher Bezeichnungen, nicht als Ersatz für vorhandene Pokémon-Database-Angaben.
4. Keine Vermutungen bei unklaren Daten: Abweichungen oder fehlende Informationen werden markiert und gezielt nachrecherchiert.
5. Die Nationaldex-Übersicht liefert die 1.025 Basis-Pokémon; zusätzliche Formseiten sind gesondert zu prüfen, damit Regionalformen und spielrelevante Formen nicht mit eigenen Arten verwechselt oder ausgelassen werden.


## Abrufregeln und Datenerfassungsstrategie (27.11.2026)

Vor einer automatisierten Vollerfassung wurde die öffentlich zugängliche `robots.txt` geprüft:
- Für allgemeine Crawler ist ein `Crawl-delay: 2` angegeben.
- Zusätzlich existiert ein öffentlicher Meta-Beitrag auf Pokémon Database, in dem der Betreiber automatisiertes massenhaftes Abrufen ausdrücklich als unerwünscht beschreibt und auf Schutzmechanismen gegen Scraper hinweist.
- Deshalb wird **kein aggressiver Vollseiten-Scraper** über 700+ Einzelprofile eingerichtet. Die Website bleibt unsere maßgebliche manuelle Referenz; die systematische Massendatenbasis muss aus dafür geeigneten/offenen Spieldatensätzen kommen.
- Bei gezielten Einzelprüfungen werden die jeweilige Pokémon-Seite und ausdrücklich die Karmesin/Purpur-Ansicht geprüft. Unklare oder abweichende Angaben werden mit URL und Sachverhalt protokolliert.
- Die Nationaldex-Übersicht dient als Index, nicht als Beleg dafür, dass jedes der 1.025 Pokémon in Karmesin/Purpur verfügbar ist.

### Konsequenz für den Datenbestand
Die aktuelle PDF-Pipeline ist noch nicht vollständig: Sie verwendet PokeAPI für Namen/Typen und Fortelle für Attacken, umfasst zunächst nur die 664 Arten aus den drei Regionaldexen und hat noch keine vollständigen Evolutionsbedingungen oder Sonderformen. Diese Einschränkungen dürfen im PDF nicht als erledigt dargestellt werden.

### Geprüfte Abrufhinweise
- robots.txt: https://pokemondb.net/robots.txt
- Hinweis des Seitenbetreibers zu Scraping: https://pokemondb.net/pokebase/meta/55121/is-casual-web-scraping-strongly-frowned-upon-on-this-site

### Nächster fachlicher Arbeitsschritt
Vor einer größeren Umstellung werden repräsentative Profile aus Pokémon Database manuell mit dem aktuellen Datensatz verglichen: (1) normale Level-Entwicklung, (2) Item-Entwicklung, (3) Freundschaft/Tageszeit, (4) verzweigte Entwicklung, (5) Regionalform, (6) mehrere spielrelevante Formen. Daraus wird ein verbindliches Datenmodell für Arten, Formen, Entwicklungsbedingungen und Lernmethoden abgeleitet. Erst danach wird die PDF-Pipeline umgestellt.


## Verbindliche Kopfzeile der Pokémon-Datenblätter: drei Sprachen

Auf Nutzerwunsch werden die Namen künftig in dieser Reihenfolge direkt oben im Kopf jedes Datenblatts angezeigt:

1. **Deutsch** (zuerst)
2. **Japanisch** (zweite Position, originale japanische Schriftzeichen)
3. **Englisch** (dritte Position)

Die drei Namen gehören in die Kopfzeile des jeweiligen Pokémon-Datenblatts und nicht nur in eine separate Sprachliste. Die deutsche Bezeichnung bleibt der primäre Anzeigename und Sortier-/Orientierungspunkt. Die PDF-Schriftarten müssen japanische Zeichen zuverlässig unterstützen. Für Formen und Regionalformen sind die jeweils passenden sprachlichen Bezeichnungen getrennt zu erfassen.


## Stichproben-Audit der Pokémon-Database-Profile (27.11.2026)

Die Profilseiten wurden auf typische Sonderfälle geprüft. Ergebnis: Die Seiten sind als manuelle Referenz gut geeignet, aber die Evolutionsgrafik muss stets auf die konkrete Spielgeneration eingegrenzt werden.

### Geprüfte Fälle

- **Nachtara / Umbreon:** Die Seite nennt die Verzweigung von Evoli zu Psiana bei hoher Freundschaft am Tag und zu Nachtara bei hoher Freundschaft in der Nacht. Sie listet daneben auch Stein-Entwicklungen und Feelinara-Bedingungen aus anderen Generationen. Für unseren Datensatz dürfen nur die in Karmesin/Purpur geltenden Bedingungen übernommen werden. Die Seite führt die Sprachformen English, Japanese und German getrennt auf.
- **Scherox / Scizor:** Die Seite zeigt die Entwicklung von Sichlor über Tausch mit Metallmantel sowie eine zusätzliche Entwicklung zu Axantor mit Schwarzaugit. Das illustriert, warum eine bloße Kette ohne Spiel-/Formkontext unzureichend ist. Das Profil führt außerdem die lokalen Nummern für Karmesin/Purpur sowie die drei Sprachbezeichnungen.
- **Mauzi / Meowth:** Das Profil unterscheidet Kanto-, Alola- und Galar-Form und zeigt für diese Formen separate Typ-/Datenblöcke und Lernlisten. Die Formen müssen im PDF als getrennte Datensätze geführt werden, wenn sie in Karmesin/Purpur verfügbar bzw. übertragbar sind. Das Sprachfeld der Seite nennt Deutsch, Japanisch und Englisch.

### Konsequenzen für die Erfassung

1. Die drei Namen werden aus der deutschen, japanischen und englischen Sprachdatenquelle übernommen; japanische Schriftzeichen müssen im PDF mit einer CJK-fähigen Schrift ausgegeben werden.
2. Formen erhalten eigene Form-IDs und, soweit vorhanden, eigene Namen, Typen, Attacken und Verfügbarkeitskennzeichnung.
3. Evolutionsbedingungen werden nicht pauschal aus einer generationsübergreifenden Grafik kopiert. Sie müssen für Karmesin/Purpur bestätigt werden.
4. Attacken werden ausschließlich aus der ausdrücklich ausgewählten Scarlet/Violet-Ansicht übernommen; die direkt daneben angebotene Legends: Z-A-Ansicht ist nicht Teil dieses Projekts.

### Verwendete Stichprobenprofile

- https://pokemondb.net/pokedex/umbreon
- https://pokemondb.net/pokedex/scizor
- https://pokemondb.net/pokedex/meowth


## Neue Hauptreferenz für Entwicklungsreihen: Pokémon Database Evolution Guide

Nutzer hat auf die Generation-9-Sektion des Evolution Guides hingewiesen:
https://pokemondb.net/evolution#evo-g9

Die Seite wurde geöffnet und die Generation-9-Sektion geprüft. Sie gruppiert Pokémon nach Entwicklungsreihen und nennt die jeweiligen Bedingungen (z. B. Level, Item, Freundschaft, Tageszeit, besondere Aktionen/Attacken). Damit ist sie eine deutlich bessere Arbeitsgrundlage für die systematische Erfassung der Evolutionsketten als die bisherige leere Platzhaltersektion im PDF-Generator.

### Auswertungshinweise
- Die Seite erklärt, dass die Evolutionsketten nach der Generation sortiert sind, in der die Pokémon erstmals erschienen sind; generationenübergreifende Entwicklungen stehen daher nicht zwingend in Gen 9.
- Die Seite ist ein generationsweiter Evolution Guide und nicht automatisch eine exklusive Liste der in Karmesin/Purpur verfügbaren Pokémon.
- Für jedes Karmesin/Purpur-Datenblatt muss daher zusätzlich geprüft werden, ob die betreffende Art/Form im Spiel verfügbar ist und ob die angezeigte Bedingung für Scarlet/Violet gilt.
- Formen (z. B. regionale Formen), Geschlechtsunterschiede und Verzweigungen sind separat zu erfassen, wenn die Evolutionsbedingungen oder resultierenden Formen abweichen.
- Der Guide nennt teils spielübergreifende Bedingungen. Wo er selbst einen Spielkontext nennt, diesen Kontext bewahren und bei Unklarheit die Einzelprofile bzw. Scarlet/Violet-spezifischen Angaben gegenprüfen.

### Beispiel aus der geprüften Gen-9-Sektion
- Felori → Feliospa: Level 16
- Feliospa → Maskagato: Level 36
- Kwaks → Krawalloro: Level 16
- Krawalloro → Bailonda: Level 36
- Rellor → Sanktuskrab: 1.000 Schritte im Let's-Go-Modus
- Normifin → Delfinator: Level 38 während Multiplayer-Spiel
- Rasaff → Epitaff: nach 20-maligem Einsatz von Zornesfaust

Diese Einträge zeigen, dass der Guide neben einfachen Level-Entwicklungen auch besondere Spielaktionen enthält. Die vollständige Liste ist noch systematisch gegen den Scarlet/Violet-Verfügbarkeitsbestand zu filtern und in die Datenstruktur zu übertragen.


## Bildmaterial vom Nutzer – erste Lieferung (27.11.2026)

Zwei RAR-Archive wurden lokal erfolgreich eingelesen und entpackt:

- `small_images.rar`: 1.025 PNG-Dateien, fortlaufend nach Nationaldexnummer benannt (`001.png` bis `1025.png`), jeweils 215 × 215 Pixel, RGBA.
- `alt_images.rar`: 360 PNG-Dateien mit benannten Varianten/Formen (z. B. Mega-, Gigadynamax- und Regionalformen), überwiegend 1280 × 1280 Pixel, RGBA.

### Zuordnungsregel
- Das Basisbild `NNN.png` wird über die Nationaldexnummer dem jeweiligen Basis-Pokémon zugeordnet.
- Benannte Dateien aus `alt_images` werden anhand der Nationaldexnummer und des Formnamens als separate Form-/Variantenbilder zugeordnet.
- Die Basisbilder sind für die endgültige Druckfassung mit 215 × 215 Pixeln relativ klein. Nutzer kündigt eine weitere Lieferung in höherer Auflösung an; daher vor finaler PDF-Einbindung auf diese Lieferung warten.
- Die Archive selbst bleiben zunächst Nutzer-Quelldateien; die entpackten Bilder werden nicht ohne Rücksprache vollständig in das öffentliche GitHub-Repository hochgeladen.

### Vorläufiger Umfang
Es sind 1.025 Basis-Pokémon-Bilder und 360 zusätzliche Form-/Variantenbilder vorhanden. Die Zuordnung zu den Karmesin/Purpur-Einträgen wird nach Verfügbarkeitsprüfung vorgenommen; nicht jede abgebildete Variante ist automatisch in diesen Spielen verfügbar.


## Verbindliche Bildverwendung und zweite Bildlieferung (27.11.2026)

Nutzerentscheidung zur Bildgestaltung:
- Die Dateien aus `alt_images.rar` (zusätzliche Varianten, Mega-/Gigadynamax- und Regionalform-Bilder) werden **nicht** auf die einzelnen Pokémon-Datenblätter gesetzt.
- Sie sind ausschließlich als Gestaltungsmaterial für eine Pokémon-Art-Collage auf dem Deckblatt und eventuell dezent im Inhaltsverzeichnis vorgesehen.
- Für die einzelnen Pokémon-Seiten werden die nummerierten Basis-Pokémon-Bilder bzw. die angekündigten höher aufgelösten nummerierten Bilder verwendet.

### Eingang `large_images_1.rar`
Das Archivverzeichnis wurde ausgelesen:
- 545 PNG-Dateien.
- Nummernbereich 481 bis 1025, ohne Lücken innerhalb dieses Bereichs.
- Dateinamen entsprechen der Nationaldexnummer.
- Dateigrößen variieren; Bildabmessungen/Farbprofile werden vor der Druckintegration noch stichprobenartig geprüft.
- Der Dateibereich 001–480 fehlt in diesem Teilarchiv und wird erwartet, falls dieser Teil separat geliefert wird.

Die hochauflösenden nummerierten Dateien sind die vorgesehene Bildquelle für die Pokémon-Einzelseiten, sobald der vollständige Nummernbereich vorliegt.


## Eingang hochauflösender Bildsatz 2 (27.11.2026)

Das Archiv `large_images_2.rar` wurde eingelesen und sein Inhaltsverzeichnis geprüft:
- 480 PNG-Dateien mit fortlaufenden Nationaldex-Dateinamen `001.png` bis `480.png`.
- Zusammen mit `large_images_1.rar` (481–1025) ist damit der Nummernbereich 001–1025 vollständig abgedeckt.
- Die beiden hochauflösenden Bildarchive ergeben somit 1.025 nummerierte Pokémon-Bilddateien.
- Die Bilddateien sind für die Einzelporträts vorgesehen; `alt_images.rar` bleibt ausschließlich für Deckblatt-Collage und dezente Elemente im Inhaltsverzeichnis reserviert.

Hinweis zur technischen Prüfung: Das Archiv-Inhaltsverzeichnis und die Dateinamen konnten geprüft werden. Die vollständige Bilddaten-Extraktion und Sichtkontrolle wird bei der eigentlichen Bildverarbeitung vorgenommen.


## Verfügbarkeitsindex Karmesin/Purpur erfasst (27.11.2026)

Ein spielbezogener Datensatz aus `Scotts-Thoughts/pokemon-data` wurde geprüft und als strukturierter Arbeitsindex in unser Repository übernommen:

- Datei im Projekt: `data/scarlet_violet_playable_pokemon.json`
- Quelle Arten/Formen: `pokedex/scarlet_violet.js`
- Quelle Regionaldex: `regional_dex/scarlet_violet.js`
- Erfasste kompatible Arten: **733**
- Erfasste spielrelevante Arten-/Formeinträge: **826**
- Regionale Dex-Einträge aus Paldea, Kitakami und Blaubeer-Akademie: **843**

Der Index enthält je Eintrag den englischen Formnamen, die zugrunde liegende Art, Nationaldexnummer, Typen und – soweit passend – die Regionaldex-Zuordnung. Er ist die Arbeitsgrundlage für den Abgleich mit unseren 1.025 Pokémon-Bildern und CSV-Daten.

### Wichtige Abgrenzung

„Mit Karmesin/Purpur kompatibel“ bedeutet nicht automatisch „im Spiel fangbar“. Die 733 Arten umfassen auch Pokémon, die nur über Pokémon HOME oder Events ins Spiel gelangen. Die Erwerbswege sind im JSON daher ausdrücklich noch als **nicht klassifiziert** markiert. Im nächsten Schritt werden die Einträge in regulär fangbar/DLC, HOME-Transfer und Event-exklusiv unterteilt und die Sonderformen einzeln geprüft. Reine kosmetische Varianten werden nicht automatisch zu eigenen Datenblättern.

Die 843 Regionaldex-Einträge sind nicht 843 unterschiedliche Arten: Arten, die in mehreren Regionaldexen vorkommen, können mehrfach gezählt werden. Die 733 Arten und 826 Formeinträge sind die getrennten Kennzahlen des Kompatibilitätsindex.

### Quellen- und Qualitätsnotiz

Das externe Projekt beschreibt seine Datenquellen und Gegenprüfungen im README: Lernsets/Basiswerte werden aus Bulbapedia abgeleitet und spielbezogen geprüft; andere Speziesfelder beruhen auf Spieldaten/PKHeX, Regionaldexlisten auf PokéAPI und Gegenprüfung mit Bulbapedia. Wir übernehmen hier zunächst nur den Faktenindex zu Namen/Arten/Formen/Nummern/Typen, nicht ungeprüft die gesamten Lernsets. Pokémon Database bleibt die vereinbarte erste Referenz für die manuellen Profil- und Attackenprüfungen.

- https://github.com/Scotts-Thoughts/pokemon-data
- https://github.com/Scotts-Thoughts/pokemon-data/blob/main/pokedex/scarlet_violet.js
- https://github.com/Scotts-Thoughts/pokemon-data/blob/main/regional_dex/scarlet_violet.js


## Dreisprachige Namen geprüft und ergänzt (27.11.2026)

Die Datei `data/scarlet_violet_playable_pokemon.json` wurde für alle 826 Arten-/Formeinträge um die drei vereinbarten Namensfelder erweitert:

- `names.de`: Deutsch
- `names.ja`: Japanisch in Originalschriftzeichen
- `names.en`: Englisch

**Prüfergebnis: 826 von 826 Einträgen haben alle drei Felder befüllt; keine leeren Namensfelder.**

Datenquellen:
- `pokemon_species_names.csv`: lokalisierte Grundnamen
- `pokemon_form_names.csv`: lokalisierte Formnamen, soweit für die jeweilige Sprache vorhanden

Für japanische Formen wird der japanische Grundname mit der japanischen Formbezeichnung ergänzt. Wo PokéAPI keine eigene deutsche Formbezeichnung bereitstellt, bleibt der deutsche Artname erhalten; die konkrete Form ist weiterhin über den eigenen Formeintrag/englischen Formschlüssel unterscheidbar. Beispiel: Paldean Tauros (Combat Breed) hat als deutschen Pokémon-Namen „Tauros“, während die Paldea-Form im japanischen Namen ausdrücklich bezeichnet wird.

Die Namen wurden nicht aus den englischen Bezeichnungen frei übersetzt, sondern aus den Sprachfeldern der Datenquelle übernommen. Die drei Namensfelder stehen jetzt direkt in jedem Eintrag des JSON-Arbeitsbestands.


## Erwerbswege für alle kompatiblen Pokémon/Formen ergänzt (27.11.2026)

Die JSON-Datenbank enthält jetzt für **alle 826 Arten-/Formeinträge** das Feld `acquisition` mit Kategorie, kurzer Erklärung, Vertrauensstufe und Quellenhinweis. Es gibt keine unklassifizierten Einträge mehr.

### Kategorien und Zählung

Zählung der **826 Form-/Arteneinträge**:
- Regulär fangbar: 431
- Über DLC erhältlich: 317
- Nur über Pokémon HOME übertragbar: 58
- Event-exklusiv: 20

Zählung der **733 unterschiedlichen Nationaldex-Arten** (jede Art genau einer Hauptkategorie zugeordnet):
- Regulär fangbar: 406
- Über DLC erhältlich: 287
- Nur über Pokémon HOME übertragbar: 33
- Event-exklusiv: 7

Die Zählung auf Formebene ist höher, weil einzelne Arten mehrere Formen haben. Bei Formen, die nur im Kampf entstehen oder über Items gewechselt werden, ist der Erwerbsweg vom Grund-Pokémon übernommen bzw. gesondert beschrieben.

### Recherchegrundlage

- Bulbapedia, „Pokémon availability“: Gesamtumfang von 733 kompatiblen Arten; 692 im Spiel verfügbar, fünf als event-exklusiv bezeichnet, übrige 36 über HOME oder zeitlich begrenzte Tera-Raids/Events. Außerdem Update-Historie zu HOME, Kitakami und Blaubeer-Akademie.
- Bulbapedia, „List of Pokémon by Paldea Pokédex number“: Pokémon außerhalb der drei Regionaldexlisten sowie Hinweise zu Ingame-Geschenken, besonderen Begegnungen, HOME-Transfers und Formverfügbarkeit.
- Scotts-Thoughts/pokemon-data: Regionaldex-Index; die Nummern wurden jetzt korrekt den drei Bereichen zugeordnet: Paldea 1–400, Kitakami 1–200, Blaubeer 1–243.
- Nintendo: DLC-Gebiete und HOME-Kompatibilität.

### Wichtige Leseregeln

- „Regulär fangbar“ umfasst auch normale Ingame-Geschenke, NPC-Tausche, Entwicklungen und Formwechsel, sofern kein zeitlich begrenztes Event nötig ist.
- „Über DLC erhältlich“ bedeutet, dass der konkrete Fang-/Begegnungsweg in Kitakami oder der Blaubeer-Akademie bzw. über DLC-Legendenbegegnungen liegt. Es bedeutet nicht, dass das Pokémon ohne DLC grundsätzlich nicht per Tausch/HOME ins Spiel gelangen könnte.
- „Nur über Pokémon HOME übertragbar“ bezeichnet Arten/Formen, für die kein regulärer Fangweg in Karmesin/Purpur belegt ist.
- „Event-exklusiv“ umfasst auch zeitlich begrenzte Event-/Raid-Begegnungen und spezielle Verteilungen. Daher weicht die Zahl der als Event markierten Datenbankeinträge von der engeren Bulbapedia-Angabe „fünf event-exklusive Arten“ ab.
- Einige Formzuordnungen beruhen auf dem Erwerbsweg des Grund-Pokémon oder der Formwechselmechanik. Solche Einträge sind in `acquisition.confidence` als `medium` gekennzeichnet und sollten vor dem endgültigen Druck stichprobenartig gegengeprüft werden.

Quellen:
- https://bulbapedia.bulbagarden.net/wiki/Pokemon_availability
- https://bulbapedia.bulbagarden.net/wiki/Paldea_Pok%C3%A9dex
- https://www.nintendo.com/us/whatsnew/pokemon-home-can-now-be-linked-with-pokemon-scarlet-and-pokemon-violet/
- https://www.nintendo.com/us/store/products/pokemon-scarlet-the-hidden-treasure-of-area-zero-switch/


## Hochauflösende Pokémon-Bilder nach Nationaldexnummer zugeordnet (27.11.2026)

Die beiden vom Nutzer bereitgestellten Archive wurden inventarisiert und ihre Dateinamen gegen die originale Nationaldexnummer abgeglichen:

- `large_images_2.rar`: 480 PNG-Dateien, `001.png` bis `480.png`, keine Lücken.
- `large_images_1.rar`: 545 PNG-Dateien, `481.png` bis `1025.png`, keine Lücken.
- Zusammen: 1.025 Bilder, lückenlose Abdeckung der Nationaldexnummern 1–1025, keine Überschneidung.
- Die PNGs aus dem zweiten Archiv wurden stichprobenartig geöffnet; Beispiele sind RGBA-Bilder mit hoher Auflösung (z. B. 774×774 und 828×828 Pixel). Die erste Archivdatei ließ sich im aktuellen Lauf nicht pixelweise öffnen; ihre vollständige Dateiliste und Größenangaben wurden jedoch aus dem RAR-Index ausgelesen.

### Zuordnungsregel

Jeder der 826 Datenbankeinträge enthält jetzt:
- `image.national_dex_number`
- `image.filename`
- `image.path` als Zielpfad `assets/pokemon/large/NNN.png`
- `image.source_archive`
- `image.source_member`
- `image.resolution_class` und `image.variant`

Die Zuordnung erfolgt ausschließlich über die originale Nationaldexnummer. Alle Formen einer Art verwenden dasselbe Basisbild. Alternative Formbilder aus `alt_images.rar` werden für einzelne Pokémonseiten ausdrücklich nicht verwendet.

**Wichtig zum aktuellen Stand:** Die Bildzuordnung und Zielpfade sind in der JSON-Datenbank gespeichert. Die 1.025 PNG-Binärdateien selbst sind noch nicht in das GitHub-Repository hochgeladen. Dafür ist Git LFS sinnvoll, weil es sich um insgesamt rund 577 MB unkomprimierte PNG-Daten handelt und GitHub normale Git-Dateien auf 100 MB begrenzt. Die Bilder müssen lokal unter `assets/pokemon/large/` abgelegt und mit Git LFS versioniert werden.
