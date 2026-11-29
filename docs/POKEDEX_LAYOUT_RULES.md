# Verbindliche Layoutregeln – Pokédex A4

Diese Regeln gelten für den festen A4-Pokédex-Masterrahmen und den PDF-Generator. Sie sind verbindlich; Änderungen am Grunddesign, an Feldpositionen oder Feldmaßen erfolgen nur nach ausdrücklicher Freigabe.

## 1. Unveränderlicher Seitenrahmen

- A4-Seitenformat und Master-Design bleiben fest.
- Außenrahmen, Hintergrundebenen, Feldpositionen, Feldbreiten und Feldhöhen werden nicht durch die Menge der Inhalte verändert.
- Dynamische Inhalte müssen innerhalb ihrer zugewiesenen Felder bleiben.

## 2. Entwicklungsfeld

- Das Entwicklungsfeld behält immer seine festgelegte Außenbreite und Außenhöhe.
- Es werden ausschließlich tatsächlich vorhandene Vor- und Weiterentwicklungen angezeigt.
- Nicht benötigte Entwicklungskästen entfallen vollständig; es dürfen keine leeren Platzhalterkästen erscheinen.
- Anordnung, Größe der Entwicklungsknoten, Bilder und Schrift passen sich der tatsächlichen Entwicklungsstruktur und der verfügbaren Fläche an.
- Auch bei Pokémon ohne Vor- oder Weiterentwicklung bleibt die Erhaltungsinformation sichtbar.
- Bei Pokémon mit Entwicklungsstufen steht die Erhaltungsinformation des aktuell dargestellten Pokémon ebenfalls am unteren Rand des Entwicklungsfeldes.
- Die Erhaltungsinformation bezieht sich immer auf den jeweiligen Pokédex-Eintrag, nicht pauschal auf die gesamte Entwicklungsfamilie.
- Als Datenquelle sind die bereits in der Pokémon-JSON hinterlegten Felder `acquisition.category` und `acquisition.details` zu verwenden. Keine Erhaltungsangaben erfinden oder aus der Entwicklungsfamilie ableiten.
- Die Erhaltungsart muss entsprechend den vorhandenen Daten korrekt wiedergegeben werden, z. B. regulär fangbar, DLC, Pokémon HOME/Übertragung aus anderen Spielen oder Event-/Sonderverteilung.

## 3. Attackenfeld

- Das Attackenfeld behält immer seine festgelegte Außenbreite und Außenhöhe.
- Es werden genau so viele Attackenzeilen erzeugt, wie Level-up-Attacken im Datensatz vorhanden sind; es gibt keine leeren Restzeilen.
- Zeilenhöhe und Schriftgröße skalieren dynamisch gemeinsam, sodass die Tabelle die gesamte verfügbare Feldfläche ausfüllt.
- Die Schriftgröße darf innerhalb sinnvoller, im Generator definierter Mindest- und Höchstwerte angepasst werden; bei Grenzfällen muss die Darstellung lesbar bleiben und darf nicht aus dem Feld laufen.
- Tabellenkopf, Spaltenstruktur und Feldgrenzen bleiben Bestandteil des festen Designs.

## 4. Allgemeine Priorität

1. Feste Master-Geometrie und Feldgrenzen einhalten.
2. Alle verfügbaren und belegten Inhalte korrekt darstellen.
3. Keine leeren Entwicklungs- oder Attacken-Platzhalter erzeugen.
4. Inhalte innerhalb des jeweiligen Feldes dynamisch und lesbar anordnen.

Diese Spezifikation ist die verbindliche Grundlage für die Umsetzung im PDF-Generator.
