# Skadi's & Kilian's Pokédex

Ein deutsch- und japanischsprachiger Pokédex für **Pokémon Karmesin & Purpur** – einschließlich der Inhalte aus **Die Türkisgrüne Maske**, **Der Indigoblaue Diskus** sowie Pokémon, die über **Pokémon HOME** in Karmesin oder Purpur spielbar bzw. übertragbar sind.

## Datenumfang

Der synchronisierte Datenbestand umfasst:

| Inhalt | Umfang |
|---|---:|
| Unterschiedliche Pokémon-Arten | **733** |
| Pokémon- und Formeinträge | **826** |
| Regionale Pokédex-Zuordnungen | **843** |
| Deutsche Pokédex-Beschreibungen | **826** |
| Einträge mit Level-up-Attacken | **826** |
| Level-up-Attacken insgesamt | **11.978** |

Die Datenbank enthält deutsche, japanische (Originalschrift) und englische Pokémon-Namen. Attacken werden mit deutschem und japanischem Namen sowie Typ, Stärke und AP geführt.

**Wichtig zum Umfang der Attackendaten:** Enthalten sind ausschließlich Attacken, die ein Pokémon durch Levelaufstieg erlernt. TM-, Zucht-, Erinnerungs- und sonstige Lernmethoden sind nicht Bestandteil dieser Level-up-Liste.

## Entwicklungsdaten

Die Entwicklungsfamilien und Entwicklungsbedingungen liegen zusätzlich und getrennt in `data/evolution_chains.json`. Die Zuordnung umfasst 733 Arten und 826 Formeinträge. Formabhängige Bedingungen werden für die kompakte Darstellung im PDF teilweise zusammengefasst.

## Verbindliche Layoutvorgaben für das Pokédex-PDF

Das gewünschte Pokédex-Layout orientiert sich an einer festen A4-Mastervorlage im Sammelkartenstil. Die äußere Gestaltung und die Positionen der Inhaltsbereiche sind fest vorgegeben und dürfen nicht automatisch verschoben, vergrößert oder verkleinert werden.

### Ebenen und Hintergrund

Die PDF-Seite wird aus drei Ebenen aufgebaut. Die Reihenfolge ist verbindlich:

1. **Typabhängiger Hintergrund ganz hinten:** Für jeden der 18 Pokémon-Typen ist eine eigene Hintergrundgestaltung vorgesehen.
2. **Feste, transparente A4-Mastervorlage darüber:** Der goldgelbe Außenrahmen und die fest gestalteten Felder liegen über dem Hintergrund. Transparente Bereiche der Vorlage müssen den Typ-Hintergrund durchscheinen lassen.
3. **Dynamische Pokémon-Inhalte ganz vorne:** Pokémon-Daten, Bilder, Entwicklungsbaum, Erhalt-Informationen und Attackentabelle werden in die dafür vorgesehenen Bereiche gesetzt.

Der Hintergrund darf weder den Masterrahmen noch Texte oder andere dynamische Inhalte beeinträchtigen. Die Mastervorlage selbst bleibt in ihrer Geometrie und Gestaltung unverändert. Bei einem Pokémon mit zwei Typen wird für die Hintergrundauswahl zunächst der Primärtyp verwendet; beide Typen werden weiterhin im Kopfbereich angezeigt.

**Wichtig:** Die Transparenz der Master-PDF muss vor der Umsetzung technisch geprüft werden. Weiße, nicht transparente Flächen würden den darunterliegenden Typ-Hintergrund verdecken. Die Vorlage darf deshalb nicht einfach als undurchsichtiges Seitenbild über den Hintergrund gelegt werden.

### Inhaltsbereiche

- **Grundlayout:** A4-Seite mit goldgelbem Außenrahmen. Die Typ-Hintergründe werden passend zu den 18 Pokémon-Typen bereitgestellt.
- **Pokémon-Kopfbereich:** Pokémon-Nummer und deutscher Name, japanischer Originalname sowie englischer Name und Typ(en).
- **Pokédex-Eintrag (grüner Bereich):** Die Beschreibung wird in dem dafür vorgesehenen festen Feld dargestellt.
- **Entwicklungsbaum (roter Bereich):** Es werden ausschließlich tatsächlich vorhandene Vor- und Weiterentwicklungen angezeigt. Leere Platzhalterboxen entfallen. Bei Verzweigungen passt sich die Anordnung sowie die Größe von Pokémon-Abbildungen und Beschriftungen an den verfügbaren Platz an.
- **Erhalt / Fundort:** Die Angaben zum Erhalt des Pokémon der aktuellen Pokédex-Seite stehen immer am unteren Rand des Entwicklungsbereichs – auch dann, wenn das Pokémon eine Entwicklungsreihe besitzt. Bei Pokémon ohne Entwicklung kann der übrige Bereich für diese Angaben genutzt werden. Verwendet werden ausschließlich die vorhandenen JSON-Felder `acquisition.category` und `acquisition.details`; fehlende Angaben werden nicht erfunden oder aus anderen Einträgen der Entwicklungsfamilie übernommen.
- **Attacken (blauer Bereich):** Die Feldgröße und Position bleiben fest. Es erscheinen nur tatsächlich vorhandene Level-up-Attacken, ohne Leerzeilen. Die Anzahl der Tabellenzeilen entspricht exakt der Anzahl der Attacken des jeweiligen Eintrags. Zeilenhöhe und Schriftgröße werden gemeinsam so angepasst, dass die Tabelle die verfügbare Höhe ausfüllt und die Inhalte lesbar bleiben. Dafür gelten sinnvolle Mindest- und Höchstwerte für die Schriftgröße.
- **Priorität bei der Anpassung:** Zuerst bleiben die Geometrie der Mastervorlage und die inhaltliche Richtigkeit erhalten. Danach werden ausschließlich die dynamischen Inhalte innerhalb der festgelegten Bereiche passend angeordnet und skaliert.

Diese Vorgaben beschreiben das verbindliche Ziel-Layout. Die vollständige technische Umsetzung im PDF-Generator ist ein eigener Umsetzungsschritt; ein bereits erfolgreicher PDF-Build belegt daher nicht automatisch, dass alle hier beschriebenen Layoutregeln schon umgesetzt sind.

## Master-PDF und benötigte Hintergrunddateien

Die originale A4-Mastervorlage wurde in dieser Unterhaltung bereitgestellt, liegt aber **noch nicht als Datei im GitHub-Repository**. Der Upload ist für den nächsten Schritt am PC vorgesehen.

- Vorgesehener Ablageort der Mastervorlage: `assets/pokedex_master_v1_frame.pdf`.
- Nach dem Upload muss geprüft werden, ob die Vorlage echte transparente Bereiche enthält und ob ihre Seitengröße und Ausrichtung exakt zum A4-Generator passen.
- Die 18 typabhängigen Hintergrunddateien müssen ebenfalls im Repository vorhanden sein bzw. dort ergänzt werden. Sie werden getrennt von der Mastervorlage verwaltet.
- Erst wenn die Master-PDF und die benötigten Hintergründe im Repository liegen, kann der Generator sie zuverlässig aus dem Repository laden.
- Bis dahin darf der PDF-Generator nicht so geändert werden, dass eine nicht vorhandene Master-PDF als bereits verfügbare Datei vorausgesetzt wird.

## Bilder

Die Pokémon-Abbildungen liegen im Verzeichnis `assets/pokemon/large/` und werden mit **Git Large File Storage (Git LFS)** versioniert. Die Datenbank verweist über `image.path` auf die jeweiligen Bilddateien. Beim PDF-Build wird das Repository einschließlich der LFS-Dateien ausgecheckt.

## PDF erstellen

Das vollständige A4-PDF wird mit GitHub Actions erzeugt:

1. Öffne im Repository den Reiter **Actions**.
2. Wähle den Workflow **„Vollständigen Pokédex als PDF erstellen“**.
3. Klicke auf **Run workflow** und bestätige den Start.
4. Öffne nach Abschluss den erfolgreichen Workflow-Lauf.
5. Lade unter **Artifacts** das Artefakt **`skadis-kilians-pokedex-vollbestand`** herunter und entpacke die ZIP-Datei.

Der Generator liegt unter `tools/build_pokedex_from_json.py`. Er erstellt das PDF aus der vollständigen Pokémon-Datenbank und den separaten Entwicklungsdaten. Die japanische Schrift wird im PDF über eine japanische CID-Schrift eingebettet bzw. bereitgestellt.

### Geprüfter Build vom 28. November 2026

- Workflow-Lauf: [Erfolgreicher PDF-Build](https://github.com/CreaperTino/skadis-kilians-pokedex/actions/runs/46151712743)
- Ergebnis: **827 A4-Seiten** – eine Titelseite und 826 Pokémon-/Formeinträge.
- Die Stichprobenprüfung kontrollierte unter anderem Bilder, japanische Schriftzeichen, Entwicklungsfamilien und Attackentabellen.
- Das Artefakt ist zeitlich begrenzt verfügbar. GitHub zeigt das jeweilige Ablaufdatum direkt beim Artefakt an.

## Datenstruktur

- `data/scarlet_violet_playable_pokemon.json` – vollständige Pokémon-, Form-, Beschreibungs-, Bildreferenz- und Level-up-Attackendaten.
- `data/evolution_chains.json` – Entwicklungsfamilien und Entwicklungsbedingungen.
- `assets/pokemon/large/` – Pokémon-Abbildungen (Git LFS).
- `assets/pokedex_master_v1_frame.pdf` – vorgesehene A4-Mastervorlage (noch am PC hochzuladen).
- `assets/backgrounds/types/` – vorgesehener Ablageort für die 18 Typ-Hintergründe; Verzeichnis/Dateien müssen vor dem Generator-Build angelegt bzw. bestätigt werden.
- `tools/build_pokedex_from_json.py` – PDF-Generator.
- `.github/workflows/build-pokedex-full.yml` – Workflow zur Prüfung und PDF-Erstellung.
- `docs/POKEDEX_LAYOUT_RULES.md` – verbindliche technische Layoutregeln für die Umsetzung der A4-Mastervorlage.

## Quellen und Datenhinweise

- [PokéAPI](https://github.com/PokeAPI/pokeapi) – unter anderem Pokémon-Arten, Formen, Namen und Entwicklungsdaten.
- [Pokémon Learnsets](https://github.com/Fortelle/pokemon-learnsets) – Lernset-Daten für Pokémon Karmesin und Purpur.

Datenumfang und Spielkompatibilität beziehen sich auf Pokémon, die in Karmesin/Purpur einschließlich DLC und HOME-Übertragung verfügbar sind. Die Daten werden strukturiert aufbereitet; bei der Interpretation einzelner spielversions- oder formabhängiger Sonderfälle ist die jeweilige Datenquelle maßgeblich.
