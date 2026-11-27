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
