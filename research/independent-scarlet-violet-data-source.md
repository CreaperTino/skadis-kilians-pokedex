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
