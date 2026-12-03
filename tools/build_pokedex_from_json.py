#!/usr/bin/env python3
"""Build the V4 Pokédex cards from the existing complete JSON database."""
from __future__ import annotations

import argparse
import html
import json
import math
import re
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "scarlet_violet_playable_pokemon.json"
EVOLUTIONS = ROOT / "data" / "evolution_chains.json"
FRAME = ROOT / "assets" / "backgrounds" / "frame" / "Pokedex_Rahmen_V4.png"
FULL_BACKGROUNDS = ROOT / "assets" / "backgrounds" / "full"
POKEMON_BACKGROUNDS = ROOT / "assets" / "backgrounds" / "types"
OUTPUT = ROOT / "output" / "Skadis_Kilians_Pokedex_V4_Inhaltsverzeichnis.pdf"

# The approved coordinates use a 1447 by 2048 reference canvas.
REF_W, REF_H = 1447, 2048
ART_WINDOW = (62, 260, 975, 549)
EEVEE_ART = (320, 304, 460, 460)

TYPE_FILES = {
    "Bug": "Kaefer", "Dark": "Unlicht", "Dragon": "Drache",
    "Electric": "Elektro", "Fairy": "Fee", "Fighting": "Kampf",
    "Fire": "Feuer", "Flying": "Flug", "Ghost": "Geist",
    "Grass": "Pflanze", "Ground": "Boden", "Ice": "Eis",
    "Normal": "Normal", "Poison": "Gift", "Psychic": "Psycho",
    "Rock": "Gestein", "Steel": "Stahl", "Water": "Wasser",
}
TYPE_LABELS = {
    **TYPE_FILES,
    "Bug": "Käfer",
}
FIELD_COLOR = "#F4E7CB"
COPYRIGHT_TEXT = "©Copyright Tino Meier"
TYPE_FIELD_BOXES = ((1096, 351, 110, 35), (1252, 351, 103, 35))

# Section panel interiors are inset from the fixed gold frame.
FIELD_AREAS = (
    (1096, 351, 110, 35, 0.75, (1151, 368)),
    (1252, 351, 103, 35, 0.75, (1303, 368)),
    (1078, 504, 290, 287, 0.65, (1222, 650)),
    (82, 867, 1283, 389, 0.65, (700, 1100)),
    (82, 1328, 1283, 619, 0.80, (700, 1700)),
)
ANCHORS = {
    "types": (1216.5, 298.5),
    "description": (1216.5, 478.0),
    "evolution": (333.0, 896.0),
    "attacks": (333.0, 1358.5),
}


def image_path(entry: dict) -> Path:
    relative = (entry.get("image") or {}).get("path")
    if not relative:
        number = int(entry.get("national_dex_number", 0))
        return ROOT / "assets" / "pokemon" / "large" / f"{number:03d}.png"
    path = (ROOT / relative).resolve()
    if ROOT.resolve() not in path.parents:
        raise ValueError(f"Unsicherer Bildpfad im Datensatz: {relative}")
    return path


def load_evolution_index() -> dict:
    data = json.loads(EVOLUTIONS.read_text(encoding="utf-8"))
    by_species = {}
    for chain in data.get("chains", []):
        family = chain.get("family", [])
        edges = chain.get("evolutions", [])
        names = {node.get("species_id"): node.get("names", {}) for node in family}
        for node in family:
            species_id = node.get("species_id")
            if species_id is not None:
                by_species[species_id] = {
                    "family": family,
                    "edges": edges,
                    "names": names,
                    "incoming": [edge for edge in edges if edge.get("to") == species_id],
                    "outgoing": [edge for edge in edges if edge.get("from") == species_id],
                }
    return by_species


def condition_summaries(edges: list[dict]) -> list[str]:
    summaries = []
    seen = set()
    for edge in edges:
        condition = edge.get("condition", {})
        text = condition.get("description") or condition.get("trigger_de") or condition.get("trigger") or ""
        text = re.sub(r"; Form-ID \d+ erforderlich", "", text)
        text = re.sub(r"; Formbedingung:.*$", "", text)
        item = condition.get("trigger_item", {}).get("name_de")
        if item and item not in text:
            text = f"{text}: {item}".strip(": ")
        if text and text not in seen:
            summaries.append(text)
            seen.add(text)
    return summaries


def unique_types(entry: dict) -> list[str]:
    result = []
    for type_name in entry.get("types", []):
        if type_name in TYPE_FILES and type_name not in result:
            result.append(type_name)
    if not result:
        return ["Normal", "Normal"]
    if len(result) == 1:
        return [result[0], result[0]]
    return result


TOC_FORM_LABELS = {
    "Tauros": "Kantoform",
    "Paldean Tauros (Aqua Breed)": "Aquaform",
    "Paldean Tauros (Blaze Breed)": "Flammenform",
    "Paldean Tauros (Combat Breed)": "Kampf-Form",
    "Wooper": "Johtoform",
    "Paldean Wooper": "Paldeaform",
    "Meowstic": "männlich",
    "Meowstic (Female)": "weiblich",
    "Minior": "Meteorform",
    "Minior (Core)": "Kernform",
    "Eiscue": "Eisform",
    "Eiscue (Noice)": "Noiceform",
    "Indeedee": "männlich",
    "Indeedee (Female)": "weiblich",
    "Basculegion": "männlich",
    "Basculegion (Female)": "weiblich",
    "Oinkologne": "männlich",
    "Oinkologne (Female)": "weiblich",
    "Palafin": "Normalform",
    "Palafin (Hero)": "Heldenform",
    "Gimmighoul": "Truhenform",
    "Gimmighoul (Roaming)": "Wanderform",
}
CARD_GENDER_SYMBOLS = {
    "Meowstic": "♂", "Meowstic (Female)": "♀",
    "Indeedee": "♂", "Indeedee (Female)": "♀",
    "Basculegion": "♂", "Basculegion (Female)": "♀",
    "Oinkologne": "♂", "Oinkologne (Female)": "♀",
}


def toc_label(entry: dict, duplicate_names: Counter) -> str:
    names = entry.get("names", {})
    german = names.get("de") or entry.get("entry_name") or "Unbekannt"
    if duplicate_names[german] <= 1:
        return german
    entry_name = str(entry.get("entry_name") or "")
    form = TOC_FORM_LABELS.get(entry_name)
    if form:
        return f"{german} ({form})"
    english = names.get("en")
    suffix = entry_name or english or str(entry.get("national_dex_number", ""))
    return f"{german} ({suffix})"


def german_name_sort_key(text: str) -> str:
    # Treat umlauts as their base vowel for a familiar German dictionary order.
    return text.casefold().translate(str.maketrans({"ä": "a", "ö": "o", "ü": "u", "ß": "ss"}))


def draw_contents_pages(canvas_obj, entries: list[dict], page_width: float,
                        page_height: float) -> tuple[int, dict[int, int]]:
    """Draw an alphabetic German contents section and return card-page mapping."""
    names = [entry.get("names", {}).get("de") or entry.get("entry_name") or "Unbekannt"
             for entry in entries]
    duplicate_names = Counter(names)
    alphabetical = sorted(
        entries,
        key=lambda entry: (
            german_name_sort_key(toc_label(entry, duplicate_names)),
            toc_label(entry, duplicate_names).casefold(),
            str(entry.get("entry_name", "")).casefold(),
        ),
    )

    columns = 2
    rows_per_column = 46
    per_page = columns * rows_per_column
    toc_pages = math.ceil(len(entries) / per_page)
    card_pages = {id(entry): toc_pages + index for index, entry in enumerate(entries, 1)}

    margin = 42
    column_gap = 28
    column_width = (page_width - 2 * margin - column_gap) / columns
    top_y = page_height - 124
    line_height = 14.5
    font_name = "Rajdhani"
    font_size = 9.5

    for page_index in range(toc_pages):
        canvas_obj.setFillColor(colors.HexColor("#F4E7CB"))
        canvas_obj.rect(0, 0, page_width, page_height, stroke=0, fill=1)
        canvas_obj.setFillColor(colors.HexColor("#17233D"))
        canvas_obj.setFont("Orbitron", 21)
        canvas_obj.drawString(margin, page_height - 52, "INHALTSVERZEICHNIS")
        canvas_obj.setFont(font_name, 11)
        canvas_obj.setFillColor(colors.HexColor("#45536A"))
        canvas_obj.drawString(margin + 1, page_height - 75,
                              "Pokédex Karmesin/Purpur · alphabetisch nach deutschem Namen")
        canvas_obj.setStrokeColor(colors.HexColor("#C59634"))
        canvas_obj.setLineWidth(1.2)
        canvas_obj.line(margin, page_height - 91, page_width - margin, page_height - 91)
        divider_x = margin + column_width + column_gap / 2
        canvas_obj.setStrokeColor(colors.HexColor("#D7C79F"))
        canvas_obj.setLineWidth(0.5)
        canvas_obj.line(divider_x, 48, divider_x, page_height - 108)

        start = page_index * per_page
        page_entries = alphabetical[start:start + per_page]
        for column_index in range(columns):
            column_entries = page_entries[
                column_index * rows_per_column:(column_index + 1) * rows_per_column
            ]
            x = margin + column_index * (column_width + column_gap)
            dex_right = x + column_width - 35
            canvas_obj.setFont(font_name, 8.5)
            canvas_obj.setFillColor(colors.HexColor("#45536A"))
            canvas_obj.drawRightString(dex_right, page_height - 108, "Nat. Dex")
            canvas_obj.drawRightString(x + column_width, page_height - 108, "Seite")
            for row, entry in enumerate(column_entries):
                y = top_y - row * line_height
                label = toc_label(entry, duplicate_names)
                page_ref = str(card_pages[id(entry)])
                dex_number = f"{int(entry.get('national_dex_number', 0)):03d}#"
                available_name_width = column_width - 78
                size = font_size
                while pdfmetrics.stringWidth(label, font_name, size) > available_name_width and size > 7.5:
                    size -= 0.5
                label_width = pdfmetrics.stringWidth(label, font_name, size)
                canvas_obj.setFont(font_name, size)
                canvas_obj.setFillColor(colors.HexColor("#17233D"))
                canvas_obj.drawString(x, y, label)
                leader_start = x + label_width + 5
                leader_end = dex_right - pdfmetrics.stringWidth(dex_number, font_name, font_size) - 7
                if leader_end > leader_start + 3:
                    canvas_obj.saveState()
                    canvas_obj.setStrokeColor(colors.HexColor("#9A927F"))
                    canvas_obj.setLineWidth(0.45)
                    canvas_obj.setDash([0.6, 1.8], 0)
                    canvas_obj.line(leader_start, y + 2.4, leader_end, y + 2.4)
                    canvas_obj.restoreState()
                canvas_obj.setFont(font_name, font_size)
                canvas_obj.setFillColor(colors.HexColor("#17233D"))
                canvas_obj.drawRightString(dex_right, y, dex_number)
                canvas_obj.drawRightString(x + column_width, y, page_ref)

        canvas_obj.setFont(font_name, 9)
        canvas_obj.setFillColor(colors.HexColor("#45536A"))
        canvas_obj.drawCentredString(page_width / 2, 25, str(page_index + 1))
        canvas_obj.setFont(font_name, 7.5)
        canvas_obj.setFillColor(colors.HexColor("#17233D"))
        canvas_obj.drawCentredString(page_width / 2, 8, COPYRIGHT_TEXT)
        canvas_obj.showPage()

    return toc_pages, card_pages


def blend_backgrounds(first: PILImage.Image, second: PILImage.Image) -> PILImage.Image:
    """V4 blend: first type at left, second at right, gradual change from 25%-75%."""
    first = first.convert("RGB")
    second = second.convert("RGB").resize(first.size, PILImage.Resampling.LANCZOS)
    width, height = first.size
    ramp = PILImage.new("L", (width, 1))
    ramp.putdata([
        round(255 * min(1.0, max(0.0, (x / max(1, width - 1) - 0.25) / 0.50)))
        for x in range(width)
    ])
    mask = ramp.resize((width, height), PILImage.Resampling.NEAREST)
    return PILImage.composite(second, first, mask)


def cover_crop(image: PILImage.Image, size: tuple[int, int]) -> PILImage.Image:
    """Resize without stretching, then crop the center to the requested window."""
    target_w, target_h = size
    scale = max(target_w / image.width, target_h / image.height)
    resized = image.resize(
        (round(image.width * scale), round(image.height * scale)),
        PILImage.Resampling.LANCZOS,
    )
    left = (resized.width - target_w) // 2
    top = (resized.height - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Orbitron", str(ROOT / "assets/fonts/Orbitron/Orbitron-Variable.ttf")))
    pdfmetrics.registerFont(TTFont("Rajdhani", str(ROOT / "assets/fonts/Rajdhani/Rajdhani-Medium.ttf")))
    pdfmetrics.registerFont(TTFont("MPlus", str(ROOT / "assets/fonts/MPLUSRounded1c-Regular.ttf")))


def px_x(value: float, sx: float) -> float:
    return value * sx


def px_y_top(value: float, sy: float, page_height: float) -> float:
    return page_height - value * sy


def draw_centered(canvas_obj, text: str, x: float, center_y: float, font: str,
                  font_px: float, sx: float, sy: float, page_height: float,
                  color="#17233D") -> None:
    size = font_px * sx
    ascent, descent = pdfmetrics.getAscentDescent(font, size)
    baseline = px_y_top(center_y, sy, page_height) - (ascent + descent) / 2
    canvas_obj.setFont(font, size)
    canvas_obj.setFillColor(colors.HexColor(color))
    canvas_obj.drawCentredString(px_x(x, sx), baseline, text)


def draw_centered_horizontal_fit(canvas_obj, text: str, x: float, center_y: float,
                                 font: str, font_px: float, max_width_px: float,
                                 sx: float, sy: float, page_height: float,
                                 color="#17233D", outline_color="#17233D") -> None:
    """Keep type size, fit long text horizontally, and outline it for contrast."""
    size = font_px * sx
    text_width = pdfmetrics.stringWidth(text, font, size)
    scale_x = min(1.0, max_width_px * sx / max(text_width, 1))
    ascent, descent = pdfmetrics.getAscentDescent(font, size)
    baseline = px_y_top(center_y, sy, page_height) - (ascent + descent) / 2
    canvas_obj.saveState()
    canvas_obj.translate(px_x(x, sx), baseline)
    canvas_obj.scale(scale_x, 1)
    canvas_obj.setLineWidth(0.8 * sx)
    text_object = canvas_obj.beginText()
    text_object.setTextOrigin(-text_width / 2, 0)
    text_object.setFont(font, size)
    text_object.setFillColor(colors.HexColor(color))
    text_object.setStrokeColor(colors.HexColor(outline_color))
    text_object.setTextRenderMode(2)
    text_object.textLine(text)
    canvas_obj.drawText(text_object)
    canvas_obj.restoreState()


def draw_gender_marker(canvas_obj, symbol: str, center_x: float, center_y: float,
                       sx: float, sy: float, page_height: float,
                       color="#FFFFFF") -> None:
    """Draw ♂ or ♀ as vector artwork so it does not depend on font glyph support."""
    cx = center_x * sx
    cy = page_height - center_y * sy
    rx = 5.2 * sx
    ry = 5.2 * sy
    canvas_obj.saveState()
    canvas_obj.setStrokeColor(colors.HexColor(color))
    canvas_obj.setLineWidth(0.9 * sx)
    canvas_obj.circle(cx, cy, rx, stroke=1, fill=0)
    if symbol == "♂":
        end_x, end_y = cx + rx + 4.5 * sx, cy + ry + 4.5 * sy
        canvas_obj.line(cx + rx * 0.7, cy + ry * 0.7, end_x, end_y)
        canvas_obj.line(end_x, end_y, end_x - 3.2 * sx, end_y)
        canvas_obj.line(end_x, end_y, end_x, end_y - 3.2 * sy)
    else:
        stem_y = cy - ry - 4.5 * sy
        canvas_obj.line(cx, cy - ry, cx, stem_y)
        canvas_obj.line(cx - 3.6 * sx, stem_y, cx + 3.6 * sx, stem_y)
    canvas_obj.restoreState()


def draw_text(canvas_obj, text: str, x: float, center_y: float, font: str,
              font_px: float, sx: float, sy: float, page_height: float,
              color="#17233D") -> None:
    size = font_px * sx
    ascent, descent = pdfmetrics.getAscentDescent(font, size)
    baseline = px_y_top(center_y, sy, page_height) - (ascent + descent) / 2
    canvas_obj.setFont(font, size)
    canvas_obj.setFillColor(colors.HexColor(color))
    canvas_obj.drawString(px_x(x, sx), baseline, text)


def draw_paragraph(canvas_obj, text: str, x: float, y_top: float, width: float,
                   height: float, font: str, font_px: float, leading_px: float,
                   sx: float, sy: float, page_height: float,
                   color="#17233D", alignment=0) -> None:
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import Paragraph

    style = ParagraphStyle(
        name="card-text",
        fontName=font,
        fontSize=font_px * sx,
        leading=leading_px * sy,
        textColor=colors.HexColor(color),
        alignment=alignment,
        spaceBefore=0,
        spaceAfter=0,
        wordWrap="CJK",
    )
    paragraph = Paragraph(html.escape(str(text or "–")).replace("\n", "<br/>"), style)
    available_w, available_h = width * sx, height * sy
    _, used_h = paragraph.wrap(available_w, available_h)
    paragraph.drawOn(
        canvas_obj,
        x * sx,
        page_height - y_top * sy - min(used_h, available_h),
    )


def draw_header_text_field(canvas_obj, text: str, x: float, y_top: float,
                           width: float, height: float, max_width: float,
                           font: str, font_px: float, sx: float, sy: float,
                           page_height: float) -> None:
    """Wrap long localized names and shrink them only enough to stay in their field."""
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import Paragraph

    available_width = max_width * sx
    available_height = height * sy
    chosen = None
    size_px = font_px
    while size_px >= 12:
        style = ParagraphStyle(
            name="pokemon-header-field",
            fontName=font,
            fontSize=size_px * sx,
            leading=size_px * 1.08 * sy,
            textColor=colors.HexColor("#FFFFFF"),
            alignment=TA_CENTER,
            spaceBefore=0,
            spaceAfter=0,
            wordWrap="CJK",
        )
        paragraph = Paragraph(html.escape(str(text or "")), style)
        _, used_height = paragraph.wrap(available_width, available_height)
        if used_height <= available_height:
            chosen = paragraph, used_height
            break
        size_px -= 0.5

    if chosen is None:
        raise ValueError(f"Der Name passt nicht in sein Kopfzeilenfeld: {text}")
    paragraph, used_height = chosen
    bottom = page_height - (y_top + height) * sy
    paragraph.drawOn(
        canvas_obj,
        x * sx,
        bottom + (available_height - used_height) / 2,
    )


def build_information_overlay(cache_dir: Path) -> Path:
    """Tint only the transparent interior of each fixed field in the master frame."""
    output = cache_dir / "information_fields.png"
    if output.exists():
        return output

    from PIL import ImageDraw

    frame = PILImage.open(FRAME).convert("RGBA")
    frame_alpha = frame.getchannel("A")
    field_rgb = tuple(round(channel * 255) for channel in colors.HexColor(FIELD_COLOR).rgb())
    overlay = PILImage.new("RGBA", frame.size, field_rgb + (0,))
    alpha = PILImage.new("L", frame.size, 0)
    sx, sy = frame.width / REF_W, frame.height / REF_H

    for x, y, width, height, opacity, seed in FIELD_AREAS:
        x0, y0 = round(x * sx), round(y * sy)
        x1, y1 = round((x + width) * sx), round((y + height) * sy)
        seed_x, seed_y = round(seed[0] * sx) - x0, round(seed[1] * sy) - y0
        transparent_area = frame_alpha.crop((x0, y0, x1, y1))
        if transparent_area.getpixel((seed_x, seed_y)) != 0:
            raise ValueError(f"Der Transparenz-Messpunkt für ein Feld liegt nicht innen: {seed}")
        component = transparent_area.copy()
        ImageDraw.floodfill(component, (seed_x, seed_y), 255, thresh=0)
        component = component.point(lambda value: round(value * opacity))
        alpha.paste(component, (x0, y0))

    overlay.putalpha(alpha)
    overlay.save(output, format="PNG", optimize=True)
    frame.close()
    return output


def blend_files(first: Path, second: Path, size: tuple[int, int], cache: Path,
                key: str) -> Path:
    output = cache / f"{key}.jpg"
    if output.exists():
        return output
    with PILImage.open(first) as image_a, PILImage.open(second) as image_b:
        if image_a.size != size:
            image_a = image_a.resize(size, PILImage.Resampling.LANCZOS)
        blended = blend_backgrounds(image_a, image_b)
        blended.save(output, format="JPEG", quality=92, optimize=True, subsampling=0)
    return output


def draw_page(canvas_obj, entry: dict, evolution_index: dict,
              cache_dir: Path, page_width: float, page_height: float,
              page_number: int) -> None:
    sx, sy = page_width / REF_W, page_height / REF_H
    types = unique_types(entry)
    primary, secondary = types[0], types[-1]
    primary_file, secondary_file = TYPE_FILES[primary], TYPE_FILES[secondary]
    full_a = FULL_BACKGROUNDS / f"Hintergrund_{primary_file}.png"
    full_b = FULL_BACKGROUNDS / f"Hintergrund_{secondary_file}.png"
    full_key = f"full_{primary_file}_{secondary_file}_v4"
    full_path = blend_files(full_a, full_b, (2480, 3508), cache_dir, full_key)

    # The 18 scenic type images sit only in the separately specified art window.
    art_w, art_h = 975, 549
    art_a = POKEMON_BACKGROUNDS / f"Pokemon_Hintergrund_{primary_file}.png"
    art_b = POKEMON_BACKGROUNDS / f"Pokemon_Hintergrund_{secondary_file}.png"
    art_key = f"art_{primary_file}_{secondary_file}_v4"
    art_path = cache_dir / f"{art_key}.jpg"
    if not art_path.exists():
        with PILImage.open(art_a) as image_a, PILImage.open(art_b) as image_b:
            scenic = blend_backgrounds(
                cover_crop(image_a, (art_w, art_h)),
                cover_crop(image_b, (art_w, art_h)),
            )
            scenic.save(art_path, format="JPEG", quality=92, optimize=True, subsampling=0)

    # Back layers: full-card background, art-window scene, translucent panels.
    canvas_obj.drawImage(str(full_path), 0, 0, width=page_width, height=page_height)
    x, y, width, height = ART_WINDOW
    canvas_obj.drawImage(
        str(art_path), x * sx, page_height - (y + height) * sy,
        width * sx, height * sy,
    )
    # Each cream overlay is clipped to the actual transparent opening in the frame.
    field_overlay = build_information_overlay(cache_dir)
    canvas_obj.drawImage(
        str(field_overlay), 0, 0, width=page_width, height=page_height, mask="auto",
    )

    names = entry.get("names", {})
    german = names.get("de") or entry.get("entry_name") or "Unbekannt"
    japanese = names.get("ja", "")
    english = names.get("en", "")
    entry_name = str(entry.get("entry_name") or "")
    gender_symbol = CARD_GENDER_SYMBOLS.get(entry_name)
    form_label = TOC_FORM_LABELS.get(entry_name)
    german_display = german
    if not gender_symbol and form_label:
        german_display = f"{german} ({form_label})"
    number = int(entry.get("national_dex_number", 0))
    # Exact approved Evoli placement; other Pokémon use the complete art window.
    image_file = image_path(entry)
    if not image_file.is_file():
        raise FileNotFoundError(f"Pokémon-Bild fehlt: {image_file}")
    if german.casefold() == "evoli":
        ix, iy, iw, ih = EEVEE_ART
    else:
        ix, iy, iw, ih = ART_WINDOW
    with PILImage.open(image_file) as artwork:
        rgba = artwork.convert("RGBA")
        scale = min(iw / rgba.width, ih / rgba.height)
        draw_w, draw_h = rgba.width * scale, rgba.height * scale
        draw_x = ix + (iw - draw_w) / 2
        draw_y = iy + (ih - draw_h) / 2
        canvas_obj.drawImage(
            ImageReader(rgba), draw_x * sx, page_height - (draw_y + draw_h) * sy,
            draw_w * sx, draw_h * sy, mask="auto",
        )

    # Keep the fixed frame above the scenic background and transparent Pokémon PNG.
    frame = PILImage.open(FRAME)
    try:
        canvas_obj.drawImage(
            ImageReader(frame), 0, 0, width=page_width, height=page_height, mask="auto",
        )
    finally:
        frame.close()

    # Approved header zones: national number; German name; Japanese left, English right.
    dex_font_px = 57.6
    dex_half_character = pdfmetrics.stringWidth("0", "Rajdhani", dex_font_px * sx) / sx / 2
    draw_centered_horizontal_fit(
        canvas_obj, f"#{number:03d}", 266.5 - dex_half_character, 144.5,
        "Rajdhani", dex_font_px, 150,
        sx, sy, page_height, "#FFFFFF", "#000000",
    )
    page_number_text = str(page_number)
    draw_centered_horizontal_fit(
        canvas_obj, page_number_text, 1265, 158, "Rajdhani", 96, 110,
        sx, sy, page_height, "#FFFFFF", "#000000",
    )
    if gender_symbol:
        title_font_px = 31
        name_width = pdfmetrics.stringWidth(german, "Orbitron", title_font_px * sx) / sx
        marker_width, marker_gap = 17, 5
        group_left = 735 - (name_width + marker_gap + marker_width) / 2
        draw_centered(
            canvas_obj, german, group_left + name_width / 2, 114,
            "Orbitron", title_font_px, sx, sy, page_height, "#FFFFFF",
        )
        draw_gender_marker(
            canvas_obj, gender_symbol,
            group_left + name_width + marker_gap + marker_width / 2,
            114, sx, sy, page_height,
        )
    else:
        draw_centered(canvas_obj, german_display, 735, 114, "Orbitron", 31, sx, sy, page_height, "#FFFFFF")
    if japanese:
        draw_header_text_field(
            canvas_obj, japanese, 405, 145, 295, 34, 250,
            "MPlus", 22, sx, sy, page_height,
        )
    if english:
        draw_header_text_field(
            canvas_obj, english, 735, 145, 275, 34, 255,
            "Orbitron", 22, sx, sy, page_height,
        )

    # Section headings are centered on their approved anchor points.
    for title, key in [
        ("TYPEN", "types"),
        ("BESCHREIBUNG", "description"),
        ("ENTWICKLUNG", "evolution"),
        ("ATTACKEN", "attacks"),
    ]:
        anchor_x, anchor_y = ANCHORS[key]
        draw_centered(canvas_obj, title, anchor_x, anchor_y, "Rajdhani", 25, sx, sy, page_height, "#FFFFFF")

    # Put type names inside the approved field boxes, above the frame.
    for type_name, (field_x, field_y, field_w, field_h) in zip(types, TYPE_FIELD_BOXES):
        draw_centered(
            canvas_obj, TYPE_LABELS[type_name], field_x + field_w / 2,
            field_y + field_h / 2, "Rajdhani", 18, sx, sy, page_height,
        )

    description = entry.get("description_de") or "Keine Beschreibung hinterlegt."
    draw_paragraph(
        canvas_obj, description, 1092, 532, 271, 250,
        "Rajdhani", 20, 25, sx, sy, page_height, alignment=0,
    )

    # Short families get larger centered sprites above their names; Eevee keeps its approved grid.
    evolution = evolution_index.get((entry.get("evolution_ref") or {}).get("species_id"))
    if evolution:
        family = evolution["family"]
        eevee_family = len(family) == 9 and any(
            node.get("names", {}).get("de", "").casefold() == "evoli" for node in family
        )
        left, total_w = 82, 1282
        if eevee_family:
            columns, top, gap_x, gap_y, cell_h = 3, 936, 12, 9, 100
            cell_w = (total_w - gap_x * (columns - 1)) / columns
            for position, node in enumerate(family):
                row, col = divmod(position, columns)
                cell_x = left + col * (cell_w + gap_x)
                cell_y = top + row * (cell_h + gap_y)
                sid = node.get("species_id")
                node_names = node.get("names", {})
                de = node_names.get("de", "–")
                ja = node_names.get("ja", "")
                is_current = sid == (entry.get("evolution_ref") or {}).get("species_id")
                sprite_path = ROOT / "assets" / "pokemon" / "small" / f"{int(sid):03d}.png"
                if sprite_path.is_file():
                    with PILImage.open(sprite_path) as sprite:
                        sprite = sprite.convert("RGBA")
                        sprite.thumbnail((96, 96), PILImage.Resampling.LANCZOS)
                        sprite_x = cell_x + 4 + (96 - sprite.width) / 2
                        sprite_y = cell_y + 2 + (96 - sprite.height) / 2
                        canvas_obj.drawImage(
                            ImageReader(sprite), sprite_x * sx,
                            page_height - (sprite_y + sprite.height) * sy,
                            sprite.width * sx, sprite.height * sy, mask="auto",
                        )
                text_left = cell_x + 108
                text_width = cell_w - 114
                text_center = text_left + text_width / 2
                draw_centered(
                    canvas_obj, de, text_center, cell_y + 22,
                    "Rajdhani", 20 if is_current else 18, sx, sy, page_height,
                )
                if ja:
                    draw_centered(
                        canvas_obj, ja, text_center, cell_y + 42,
                        "MPlus", 15, sx, sy, page_height,
                    )
                incoming = [edge for edge in evolution["edges"] if edge.get("to") == sid]
                conditions = condition_summaries(incoming)
                if conditions:
                    draw_paragraph(
                        canvas_obj, " · ".join(conditions[:2]), cell_x + 108,
                        cell_y + 55, cell_w - 114, max(26, cell_h - 58),
                        "Rajdhani", 17.5, 20, sx, sy, page_height, alignment=1,
                    )
        else:
            columns = min(3, len(family))
            rows = math.ceil(len(family) / columns)
            top, bottom, gap_x, gap_y = 926, 1244, 12, 12
            cell_w = (total_w - gap_x * (columns - 1)) / columns
            cell_h = (bottom - top - gap_y * (rows - 1)) / rows
            for row in range(rows):
                row_nodes = family[row * columns:(row + 1) * columns]
                row_width = len(row_nodes) * cell_w + (len(row_nodes) - 1) * gap_x
                row_left = left + (total_w - row_width) / 2
                for col, node in enumerate(row_nodes):
                    position = row * columns + col
                    cell_x = row_left + col * (cell_w + gap_x)
                    cell_y = top + row * (cell_h + gap_y)
                    sid = node.get("species_id")
                    node_names = node.get("names", {})
                    de = node_names.get("de", "–")
                    ja = node_names.get("ja", "")
                    is_current = sid == (entry.get("evolution_ref") or {}).get("species_id")
                    sprite_size = min(170, cell_h * 0.50)
                    sprite_path = ROOT / "assets" / "pokemon" / "small" / f"{int(sid):03d}.png"
                    if sprite_path.is_file():
                        with PILImage.open(sprite_path) as sprite:
                            sprite = sprite.convert("RGBA")
                            sprite.thumbnail((round(sprite_size), round(sprite_size)), PILImage.Resampling.LANCZOS)
                            sprite_x = cell_x + (cell_w - sprite.width) / 2
                            sprite_y = cell_y + 2 + (sprite_size - sprite.height) / 2
                            canvas_obj.drawImage(
                                ImageReader(sprite), sprite_x * sx,
                                page_height - (sprite_y + sprite.height) * sy,
                                sprite.width * sx, sprite.height * sy, mask="auto",
                            )
                    name_y = cell_y + sprite_size + 12
                    draw_centered(
                        canvas_obj, de, cell_x + cell_w / 2, name_y,
                        "Rajdhani", 24 if is_current else 22, sx, sy, page_height,
                    )
                    if ja:
                        draw_centered(
                            canvas_obj, ja, cell_x + cell_w / 2, name_y + 20,
                            "MPlus", 17, sx, sy, page_height,
                        )
                    incoming = [edge for edge in evolution["edges"] if edge.get("to") == sid]
                    conditions = condition_summaries(incoming)
                    if conditions:
                        condition_y = name_y + (40 if ja else 22)
                        condition_height = max(18, cell_y + cell_h - condition_y - 4)
                        draw_paragraph(
                            canvas_obj, " · ".join(conditions[:2]), cell_x + 8,
                            condition_y, cell_w - 16, condition_height,
                            "Rajdhani", 17.5, 20, sx, sy, page_height, alignment=1,
                        )
    else:
        draw_centered(
            canvas_obj, "Keine Entwicklungsdaten zugeordnet",
            720, 1085, "Rajdhani", 20, sx, sy, page_height,
        )

    # The existing database has at most 32 level-up moves per entry.
    moves = entry.get("level_up_moves", [])
    columns = [
        ("Level", 75),
        ("Attacke · DE", 330),
        ("わざ · JP", 325),
        ("Typ", 195),
        ("Stärke", 145),
        ("AP", 100),
    ]
    table_x, table_top = 92, 1394
    total_width = sum(width for _, width in columns)
    table_bottom = 1938
    row_h = (table_bottom - table_top) / max(1, len(moves) + 1)
    move_font_px = min(32, max(15, row_h * 0.18))
    heading_font_px = min(22, max(15, row_h * 0.12))
    x_pos = table_x
    for label, width in columns:
        draw_centered(
            canvas_obj, label, x_pos + width / 2, table_top + row_h / 2,
            "Rajdhani", heading_font_px, sx, sy, page_height,
        )
        x_pos += width
    canvas_obj.saveState()
    canvas_obj.setStrokeColor(colors.HexColor("#536174"))
    canvas_obj.setStrokeAlpha(0.30)
    for row in range(len(moves) + 2):
        y = table_top + row * row_h
        canvas_obj.line(
            table_x * sx, page_height - y * sy,
            (table_x + total_width) * sx, page_height - y * sy,
        )
    canvas_obj.restoreState()

    for row_number, move in enumerate(moves):
        center_y = table_top + (row_number + 1.5) * row_h
        move_name = move.get("name", {})
        move_type = move.get("type", {})
        values = [
            str(move.get("level", "–")),
            move_name.get("de", "–"),
            move_name.get("ja", "–"),
            move_type.get("de", "–"),
            "–" if move.get("power") is None else str(move.get("power")),
            str(move.get("pp", "–")),
        ]
        x_pos = table_x
        for index, ((_, width), value) in enumerate(zip(columns, values)):
            font = "MPlus" if index == 2 else "Rajdhani"
            size_px = move_font_px
            if index in (1, 2):
                size_pt = size_px * sx
                max_width = (width - 10) * sx
                while pdfmetrics.stringWidth(value, font, size_pt) > max_width and size_px > 9:
                    size_px -= 1
                    size_pt = size_px * sx
            draw_centered(
                canvas_obj, value, x_pos + width / 2, center_y,
                font, size_px, sx, sy, page_height,
            )
            x_pos += width

    draw_centered_horizontal_fit(
        canvas_obj, COPYRIGHT_TEXT, REF_W / 2, 1980, "Rajdhani", 19, 360,
        sx, sy, page_height, "#FFFFFF", "#17233D",
    )
    canvas_obj.showPage()


def main() -> None:
    parser = argparse.ArgumentParser(description="V4-Karten-PDF aus dem vollständigen Pokédex erstellen")
    parser.add_argument("--pokemon", help="Nur einen Pokémon-Namen oder eine Nationaldex-Nummer ausgeben")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="Ziel-PDF")
    args = parser.parse_args()

    database = json.loads(DATA.read_text(encoding="utf-8"))
    entries = database.get("entries", [])
    total_moves = sum(len(entry.get("level_up_moves", [])) for entry in entries)
    if len(entries) != 826:
        raise ValueError(f"Erwartet 826 Einträge, gefunden {len(entries)}")
    if total_moves != 11978:
        raise ValueError(f"Erwartet 11.978 Level-up-Attacken, gefunden {total_moves}")

    if args.pokemon:
        query = args.pokemon.casefold().strip()
        selected = [
            entry for entry in entries
            if query in {
                str(entry.get("national_dex_number", "")).casefold(),
                str(entry.get("entry_name", "")).casefold(),
                str((entry.get("names") or {}).get("de", "")).casefold(),
                str((entry.get("names") or {}).get("en", "")).casefold(),
            }
        ]
        if not selected:
            raise ValueError(f"Kein passender Eintrag gefunden: {args.pokemon}")
        entries = selected

    missing = [image_path(entry) for entry in entries if not image_path(entry).is_file()]
    if missing:
        raise FileNotFoundError(f"Für {len(missing)} Einträge fehlen Pokémon-PNGs; erstes Bild: {missing[0]}")

    register_fonts()
    evolution_index = load_evolution_index()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    page_width, page_height = A4
    with tempfile.TemporaryDirectory(prefix="pokedex_v4_") as temporary:
        cache_dir = Path(temporary)
        pdf = canvas.Canvas(str(args.output), pagesize=A4, pageCompression=1)
        pdf.setTitle("Skadi & Kilians Pokédex – Kartenentwurf V4")
        pdf.setAuthor("Skadi & Kilian")
        toc_pages, _ = draw_contents_pages(pdf, entries, page_width, page_height)
        for entry_number, entry in enumerate(entries, 1):
            draw_page(
                pdf, entry, evolution_index, cache_dir, page_width, page_height,
                toc_pages + entry_number,
            )
            if entry_number % 50 == 0:
                print(f"Erstellt: {entry_number}/{len(entries)} Karten", flush=True)
        pdf.save()

    print(
        f"PDF erstellt: {args.output} | {toc_pages} Inhaltsseiten | "
        f"{len(entries)} Karten | "
        f"{sum(len(entry.get('level_up_moves', [])) for entry in entries)} Level-up-Attacken"
    )


if __name__ == "__main__":
    main()

