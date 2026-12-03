#!/usr/bin/env python3
"""Build the German Skadi & Kilian Scarlet/Violet Pokédex PDF.

This first pipeline version downloads source tables at build time and creates
an auditable PDF. It deliberately marks unsupported details instead of
inventing game data.
"""
from __future__ import annotations

import csv
import io
import os
import re
import urllib.request
from collections import defaultdict
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, NextPageTemplate
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)

POKE = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/"
FORT = "https://raw.githubusercontent.com/Fortelle/pokemon-learnsets/master/raw/scarletviolet%403.0.0/"

def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "SkadiKilianPokedex/1.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read().decode("utf-8-sig")

def csv_rows(name: str):
    return list(csv.DictReader(io.StringIO(fetch(POKE + name))))

def german_name(rows, id_field, ident):
    return next((r["name"] for r in rows
                 if r[id_field] == str(ident) and r["local_language_id"] == "6"), None)

def parse_learnset(text: str):
    data = {}
    for line in text.splitlines():
        if "\t" not in line:
            continue
        key, values = line.split("\t", 1)
        if not values.strip():
            continue
        data[key.strip()] = values.strip()
    return data

def parse_level_moves(value: str):
    result = []
    for part in value.split(","):
        bits = part.split(":")
        if len(bits) != 2:
            continue
        try:
            move_id, level = int(bits[0]), int(bits[1])
        except ValueError:
            continue
        result.append((move_id, level))
    return result

def page_chrome(canvas, doc):
    canvas.saveState()
    w, h = A4
    if doc.page == 1:
        # Cover
        canvas.setFillColor(colors.HexColor("#101b35"))
        canvas.rect(0, 0, w, h, fill=1, stroke=0)
        canvas.setStrokeColor(colors.HexColor("#f4c542"))
        canvas.setLineWidth(2)
        canvas.circle(w/2, h*0.68, 52*mm, stroke=1, fill=0)
        canvas.circle(w/2, h*0.68, 39*mm, stroke=1, fill=0)
        canvas.line(w/2-52*mm, h*0.68, w/2+52*mm, h*0.68)
        canvas.setFillColor(colors.white)
        canvas.setFont("Rajdhani", 25)
        canvas.drawCentredString(w/2, h*0.38, "Skadi´s & Kilian´s")
        canvas.setFillColor(colors.HexColor("#f4c542"))
        canvas.setFont("Orbitron", 31)
        canvas.drawCentredString(w/2, h*0.32, "POKÉDEX")
        canvas.setFillColor(colors.HexColor("#dce6f5"))
        canvas.setFont("Rajdhani", 11)
        canvas.drawCentredString(w/2, h*0.26, "Karmesin & Purpur · Paldea · Kitakami · Blaubeer-Akademie")
    else:
        canvas.setStrokeColor(colors.HexColor("#222222"))
        canvas.setLineWidth(0.5)
        canvas.line(12*mm, 14*mm, w-12*mm, 14*mm)
        canvas.setFont("Rajdhani", 8)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(12*mm, 9*mm, "Skadi´s & Kilian´s Pokédex")
        canvas.drawRightString(w-12*mm, 9*mm, str(doc.page))
    canvas.restoreState()

pdfmetrics.registerFont(TTFont('Orbitron', str(ROOT / 'assets/fonts/Orbitron/orbitron-Variable.ttf')))
pdfmetrics.registerFont(TTFont('Rajdhani', str(ROOT / 'assets/fonts/Rajdhani/Rajdhani-Medium.ttf')))
pdfmetrics.registerFont(TTFont('MPLUS', str(ROOT / 'assets/fonts/MPLUSRounded1c-Regular.ttf')))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Rajdhani",
                          fontSize=28, leading=34, textColor=colors.white, alignment=TA_CENTER))
styles.add(ParagraphStyle(name="DexTitle", parent=styles["Heading1"], fontName="Orbitron", fontSize=18, leading=22,
                          spaceAfter=5, textColor=colors.HexColor("#17233d")))
styles.add(ParagraphStyle(name="Sub", parent=styles["Heading2"], fontName="Rajdhani", fontSize=11, leading=14,
                          spaceBefore=7, spaceAfter=3))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontName="Rajdhani", fontSize=8, leading=10))
styles.add(ParagraphStyle(name="Tiny", parent=styles["BodyText"], fontName="Rajdhani", fontSize=7, leading=8))

def main():
    print("Lade Pokédex- und Namensdaten …")
    dex_rows = csv_rows("pokemon_dex_numbers.csv")
    dex_map = defaultdict(dict)
    for r in dex_rows:
        if r["pokedex_id"] in {"31", "32", "33"}:
            dex_map[int(r["species_id"])][int(r["pokedex_id"])] = int(r["pokedex_number"])

    species_rows = csv_rows("pokemon_species_names.csv")
    move_name_rows = csv_rows("move_names.csv")
    move_rows = {int(r["id"]): r for r in csv_rows("moves.csv")}
    type_name_rows = csv_rows("type_names.csv")
    pokemon_type_rows = defaultdict(list)
    for r in csv_rows("pokemon_types.csv"):
        pokemon_type_rows[int(r["pokemon_id"])].append(int(r["type_id"]))
    # pokemon_types.csv uses pokemon_id, not species_id. Resolve the
    # default (ordinary) form explicitly before looking up a species' type.
    default_pokemon_id = {
        int(r["species_id"]): int(r["id"])
        for r in csv_rows("pokemon.csv") if r["is_default"] == "1"
    }

    # Fortelle's Scarlet/Violet 3.0.0 game-specific learnsets.
    levelup = parse_learnset(fetch(FORT + "levelup.txt"))
    tm = parse_learnset(fetch(FORT + "tm.txt"))
    egg = parse_learnset(fetch(FORT + "egg.txt"))
    reminder = parse_learnset(fetch(FORT + "reminder.txt"))
    special = parse_learnset(fetch(FORT + "special.txt"))

    german_types = {int(r["type_id"]): r["name"] for r in type_name_rows
                    if r["local_language_id"] == "6"}
    german_moves = {int(r["move_id"]): r["name"] for r in move_name_rows
                    if r["local_language_id"] == "6"}
    english_moves = {int(r["move_id"]): r["name"] for r in move_name_rows
                     if r["local_language_id"] == "9"}

    # Use the union of the three in-game regional dexes, with duplicate species
    # appearing once and all regional numbers retained on the same entry.
    species_ids = sorted(dex_map, key=lambda sid: (
        min(dex_map[sid].values()), sid
    ))
    # Dex section order is Paldea, Kitakami, Blueberry; a species in multiple
    # regional dexes retains all three numbers on its own page.
    ordered = sorted(species_ids, key=lambda sid: (
        0 if 31 in dex_map[sid] else 1 if 32 in dex_map[sid] else 2,
        dex_map[sid].get(31, dex_map[sid].get(32, dex_map[sid].get(33, 999))),
        sid
    ))

    # Name IDs are species IDs in PokeAPI.
    english_species = {}
    german_species = {}
    japanese_species = {}
    for r in species_rows:
        sid = int(r["pokemon_species_id"])
        if r["local_language_id"] == "9":
            english_species[sid] = r["name"]
        elif r["local_language_id"] == "6":
            german_species[sid] = r["name"]
        elif r["local_language_id"] == "1":
            japanese_species[sid] = r["name"]

    story = []
    story.append(Spacer(1, 12*mm))
    story.append(Paragraph("Inhaltsverzeichnis", styles["DexTitle"]))
    story.append(Paragraph(
        "Die Einträge sind nach den regionalen Pokédexen sortiert. "
        "Pokémon, die in mehreren Regionaldexen vorkommen, erhalten nur ein Datenblatt; "
        "alle zugehörigen Nummern stehen gemeinsam auf diesem Blatt.", styles["Small"]))
    story.append(Spacer(1, 4*mm))
    toc_data = [["Regionaldex", "Einträge"]]
    for dex_id, label in [(31, "Paldea"), (32, "Kitakami"), (33, "Blaubeer-Akademie")]:
        count = sum(1 for sid in ordered if dex_id in dex_map[sid])
        toc_data.append([label, str(count)])
    toc_data.append(["Einzigartige Arten insgesamt", str(len(ordered))])
    toc = Table(toc_data, colWidths=[100*mm, 35*mm])
    toc.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17233d")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
        ("PADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(toc)
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph(
        "Datenstand: Scarlet/Violet Learnsets 3.0.0. "
        "Die Datenbasis umfasst hier zunächst die Arten, die in mindestens einem der drei "
        "regionalen Pokédexe geführt werden. Zusätzliche übertragbare Arten ohne Regionaldex-Eintrag "
        "sind in dieser Ausgabe nicht enthalten.", styles["Tiny"]))
    story.append(PageBreak())

    for index, sid in enumerate(ordered, 1):
        de = german_species.get(sid, f"Pokémon #{sid}")
        en = english_species.get(sid, "English name unavailable")
        ja = japanese_species.get(sid, "日本語名未登録")
        dex_numbers = []
        for did, label in [(31, "Paldea"), (32, "Kitakami"), (33, "Blaubeer-Akademie")]:
            if did in dex_map[sid]:
                dex_numbers.append(f"{label} #{dex_map[sid][did]:03d}")
        # Regional dex entries refer to species; types belong to the default
        # Pokemon form ID in PokeAPI.
        pokemon_id = default_pokemon_id.get(sid)
        types = [german_types.get(t, f"Typ {t}") for t in pokemon_type_rows.get(pokemon_id, [])]
        story.append(Paragraph(f"{index:03d} · {de}", styles["DexTitle"]))
        story.append(Paragraph(
            f"Deutsch: {de}　|　日本語: <font name='MPLUS'>{ja}</font>　|　English: {en}",
            styles["Small"]))
        story.append(Paragraph("Pokédex: " + " · ".join(dex_numbers), styles["Small"]))
        story.append(Paragraph("Typ: " + (" / ".join(types) if types else "nicht verfügbar"), styles["Small"]))

        story.append(Paragraph("Entwicklung", styles["Sub"]))
        story.append(Paragraph(
            "Entwicklungsbedingungen werden in dieser ersten automatisierten Fassung noch nicht "
            "ausgegeben, da die allgemeine PokeAPI-Evolutionsdatenbank keine vollständige, "
            "spielversionsspezifische Prüfung für Karmesin/Purpur garantiert.", styles["Tiny"]))

        key = f"{sid:04d}.00"
        story.append(Paragraph("Attacken", styles["Sub"]))
        move_table = [["Stufe", "Attacke", "Typ", "Kategorie", "Methode"]]
        for move_id, level in parse_level_moves(levelup.get(key, "")):
            m = move_rows.get(move_id, {})
            typ = german_types.get(int(m.get("type_id", 0) or 0), "—")
            cat_id = int(m.get("damage_class_id", 0) or 0)
            category = {1:"Status", 2:"Physisch", 3:"Spezial"}.get(cat_id, "—")
            name = german_moves.get(move_id, english_moves.get(move_id, f"Attacke {move_id}"))
            move_table.append([str(max(level, 0)), name, typ, category, "Level-up"])
        for method, data in [("TM", tm), ("Zucht", egg), ("Erinnerung", reminder), ("Spezial", special)]:
            ids = []
            for token in data.get(key, "").split(","):
                token = token.strip()
                if not token:
                    continue
                match = re.match(r"^(\d+)", token)
                if match:
                    ids.append(int(match.group(1)))
            for move_id in ids:
                m = move_rows.get(move_id, {})
                typ = german_types.get(int(m.get("type_id", 0) or 0), "—")
                cat_id = int(m.get("damage_class_id", 0) or 0)
                category = {1:"Status", 2:"Physisch", 3:"Spezial"}.get(cat_id, "—")
                name = german_moves.get(move_id, english_moves.get(move_id, f"Attacke {move_id}"))
                move_table.append(["—", name, typ, category, method])
        if len(move_table) == 1:
            move_table.append(["—", "Keine Attackendaten gefunden", "—", "—", "—"])
        table = Table(move_table, repeatRows=1, colWidths=[12*mm, 54*mm, 25*mm, 24*mm, 35*mm])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#e8edf5")),
            ("GRID", (0,0), (-1,-1), 0.25, colors.HexColor("#9aa3b2")),
            ("FONTSIZE", (0,0), (-1,-1), 6.5),
            ("LEADING", (0,0), (-1,-1), 8),
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("LEFTPADDING", (0,0), (-1,-1), 3),
            ("RIGHTPADDING", (0,0), (-1,-1), 3),
            ("TOPPADDING", (0,0), (-1,-1), 2),
            ("BOTTOMPADDING", (0,0), (-1,-1), 2),
        ]))
        story.append(table)
        story.append(Spacer(1, 5*mm))
        if index != len(ordered):
            story.append(PageBreak())

    doc = BaseDocTemplate(str(OUT / "Skadis_Kilians_Pokedex.pdf"),
                          pagesize=A4, leftMargin=12*mm, rightMargin=12*mm,
                          topMargin=16*mm, bottomMargin=20*mm,
                          title="Skadi's & Kilian's Pokédex")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="all", frames=frame, onPage=page_chrome)])
    doc.build(story)
    print(f"PDF erstellt: {OUT / 'Skadis_Kilians_Pokedex.pdf'}")
    print(f"Regionale Arten in dieser Ausgabe: {len(ordered)}")

if __name__ == "__main__":
    main()
