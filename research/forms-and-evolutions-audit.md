# Datenprüfung: Formen und Entwicklungen

## Ergebnis der Quellenprüfung

- Die Scarlet/Violet-Learnset-Dateien von Fortelle sind ausdrücklich auf Version 3.0.0 (Indigo Disk) bezogen. Das README nennt 733 Pokémon und 1.025 Formen für diesen Datensatz.
- Die drei Regionaldex-Listen in PokeAPI sind Paldea (Dex-ID 31), Kitakami (32) und Blaubeer-Akademie (33). Ihre Vereinigung ist nicht gleichbedeutend mit allen in Karmesin/Purpur verfügbaren oder übertragbaren Pokémon.
- Fortelles Learnsets verwenden Formschlüssel wie `0001.00`; Formvarianten haben eigene Schlüssel. Eine reine Abfrage mit `species_id + .00` reicht deshalb nicht aus, um alle Formen korrekt abzubilden.
- PokeAPI ordnet Typen einer konkreten Pokémon-ID zu, nicht direkt der Species-ID. Für die Standardform muss die Zuordnung über `pokemon.csv` (species_id → id bei is_default=1) erfolgen.
- `pokemon_evolution.csv` enthält Evolutionsbedingungen und eine Versionsgruppen-ID. Für Karmesin/Purpur ist die Versionsgruppe 25. `pokemon_species.csv` liefert zusätzlich `evolves_from_species_id`, womit sich Evolutionsfamilien rekonstruieren lassen.

## Konsequenzen für den PDF-Generator

1. Arten und Formen getrennt modellieren; Regionaldexnummern bleiben an der Art hängen.
2. Typen über die Pokémon-/Form-ID laden, nicht über die Species-ID.
3. Evolutionsfamilien über `evolves_from_species_id` aufbauen und Bedingungen der Versionsgruppe 25 zuordnen.
4. Vor Veröffentlichung stichprobenartig Sonderfälle prüfen (Freundschaft, Tageszeit, Items, geschlechtsspezifische Entwicklungen, Formwechsel und verzweigte Entwicklungsreihen).
5. Übertragbare Arten ohne Regionaldex-Eintrag separat ausweisen und nicht stillschweigend als fehlend oder nicht verfügbar behandeln.

## Offene Einschränkungen

Die vorhandene PDF-Pipeline bildet derzeit noch nicht alle Formen ab. Auch sind die Learnsets formabhängig und die vollständige, spielversionsspezifische Zuordnung aller Sonderbedingungen muss noch validiert werden. Die Zahl 733/1.025 beschreibt den Fortelle-Datensatz, nicht automatisch die endgültige Zahl der Einträge im gewünschten Familien-Pokédex.
