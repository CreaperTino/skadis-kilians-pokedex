# Pokédex-Schriftarten

## Festgelegte Schriftverwendung

- **Orbitron Variable** — Pokémon-Namen und Überschriften.
  - Datei: `assets/fonts/Orbitron/Orbitron-Variable.ttf`
- **Rajdhani Medium** — Pokédex-Daten und Nummern.
  - Datei: `assets/fonts/Rajdhani/Rajdhani-Medium.ttf`
- **M PLUS Rounded 1c Regular** — japanische Namen, Beschreibungen und Attackennamen.
  - Zieldatei: `assets/fonts/M_PLUS_Rounded_1c/MPLUSRounded1c-Regular.ttf`

Die jeweiligen SIL Open Font License-Dateien liegen in den zugehörigen Familienordnern.

## M PLUS Rounded 1c – vorbereitet, GitHub-Upload steht noch aus

Die einzelne Datei `MPLUSRounded1c-Regular.ttf` wurde bereitgestellt und technisch geprüft. Sie ist eine TrueType-Schriftdatei mit rund 6,5 MB und enthält die benötigten japanischen Kana- und Kanji-Zeichen. Ein Test mit ReportLab war erfolgreich.

**Wichtig:** Die TTF-Datei ist noch nicht in diesem GitHub-Repository vorhanden. Sie muss am PC einmalig über GitHub Desktop in den oben genannten Zielordner kopiert und committed werden.

### Upload über GitHub Desktop

1. Repository `skadis-kilians-pokedex` lokal öffnen.
2. Datei `MPLUSRounded1c-Regular.ttf` nach `assets/fonts/M_PLUS_Rounded_1c/` kopieren.
3. Commit-Nachricht: `Add M PLUS Rounded 1c font`.
4. Commit auf `main` erstellen und anschließend `Push origin` ausführen.

Nicht das ZIP-Paket hochladen, sondern ausschließlich die einzelne TTF-Datei.

Quelle: [Google Fonts – M PLUS Rounded 1c](https://github.com/google/fonts/tree/main/ofl/mplusrounded1c) · [Upstream-Projekt](https://github.com/coz-m/MPLUS_FONTS)

## Technischer Umsetzungsstatus

- [x] Orbitron- und Rajdhani-TTF-Dateien im Repository vorhanden.
- [x] M PLUS Rounded 1c Regular lokal bereitgestellt und auf japanische Glyphen geprüft.
- [ ] M PLUS Rounded 1c TTF in das Repository übertragen.
- [ ] PDF-Generator auf die drei festgelegten Schriftfamilien umstellen und die Schriftdateien einbetten.
- [ ] GitHub-Workflow so anpassen, dass die Repository-Schriften beim PDF-Build verwendet und geprüft werden.
- [ ] Erzeugte Test-PDF auf japanische Zeichen und korrekte Darstellung prüfen.

Bis die TTF-Datei im Repository liegt, darf der Generator nicht so geändert werden, dass er diese Datei bereits zwingend voraussetzt. Die bisherige japanische Ersatzschrift bleibt bis zur vollständigen Umstellung aktiv.
