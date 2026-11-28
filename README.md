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
- `tools/build_pokedex_from_json.py` – PDF-Generator.
- `.github/workflows/build-pokedex-full.yml` – Workflow zur Prüfung und PDF-Erstellung.

## Quellen und Datenhinweise

- [PokéAPI](https://github.com/PokeAPI/pokeapi) – unter anderem Pokémon-Arten, Formen, Namen und Entwicklungsdaten.
- [Pokémon Learnsets](https://github.com/Fortelle/pokemon-learnsets) – Lernset-Daten für Pokémon Karmesin und Purpur.

Datenumfang und Spielkompatibilität beziehen sich auf Pokémon, die in Karmesin/Purpur einschließlich DLC und HOME-Übertragung verfügbar sind. Die Daten werden strukturiert aufbereitet; bei der Interpretation einzelner spielversions- oder formabhängiger Sonderfälle ist die jeweilige Datenquelle maßgeblich.
