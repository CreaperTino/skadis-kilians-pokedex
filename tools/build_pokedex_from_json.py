#!/usr/bin/env python3
"""Build the complete Pokédex PDF with Japanese text, compact evolution data and artwork."""
import json, html, re, unicodedata
from pathlib import Path
from collections import defaultdict
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image
from reportlab.platypus.tableofcontents import TableOfContents

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"scarlet_violet_playable_pokemon.json"
EVOL=ROOT/"data"/"evolution_chains.json"
OUT=ROOT/"output"/"Skadis_Kilians_Pokedex.pdf"
IMAGES=ROOT/"assets"/"pokemon"/"large"
THUMBNAILS=ROOT/"output"/"thumbnails"
TYPE_DE={"Bug":"Käfer","Dark":"Unlicht","Dragon":"Drache","Electric":"Elektro","Fairy":"Fee","Fighting":"Kampf","Fire":"Feuer","Flying":"Flug","Ghost":"Geist","Grass":"Pflanze","Ground":"Boden","Ice":"Eis","Normal":"Normal","Poison":"Gift","Psychic":"Psycho","Rock":"Gestein","Steel":"Stahl","Water":"Wasser"}

def esc(v):
    return html.escape(str(v if v is not None else "–"))

def jp(v):
    return f"<font name='HeiseiKakuGo-W5'>{esc(v or '–')}</font>"

def load_evolutions():
    if not EVOL.exists():
        raise FileNotFoundError(f"Entwicklungsdatei fehlt: {EVOL}")
    data=json.loads(EVOL.read_text(encoding="utf-8"))
    by_species={}
    for chain in data.get("chains",[]):
        family=chain.get("family",[])
        names={x.get("species_id"):x.get("names",{}) for x in family}
        members={x.get("species_id"):x for x in family}
        incoming=defaultdict(list)
        outgoing=defaultdict(list)
        for edge in chain.get("evolutions",[]):
            a,b=edge.get("from"),edge.get("to")
            cond=edge.get("condition",{})
            outgoing[a].append((b,cond))
            incoming[b].append((a,cond))
        for member in family:
            sid=member.get("species_id")
            if sid is not None:
                by_species[sid]={"family":family,"incoming":incoming[sid],"outgoing":outgoing[sid],"names":names,"members":members,"edges":chain.get("evolutions",[])}
    return by_species

def condition_text(c):
    desc=c.get("description") or c.get("trigger_de") or c.get("trigger") or "Entwicklungsbedingung nicht angegeben"
    if c.get("data_note"):
        desc += " (Hinweis: ältere Datenquelle; nicht separat für Karmesin/Purpur bestätigt)"
    return desc

def summarize_conditions(conditions):
    """Collapse repeated form-specific edges while retaining the actual game condition."""
    if not conditions:
        return []
    if all(c.get("trigger")=="spin" for c in conditions):
        items=sorted({c.get("held_item",{}).get("name_de") for c in conditions if c.get("held_item",{}).get("name_de")})
        if items:
            times={c.get("time_of_day") for c in conditions}
            time_label="Tag, Nacht oder Abenddämmerung" if len(times)>1 else {"day":"tags","night":"nachts","dusk":"in der Abenddämmerung"}.get(next(iter(times)),"zu einer bestimmten Tageszeit")
            note=" (ältere Datenquelle; nicht separat für Karmesin/Purpur bestätigt)" if any(c.get("data_note") for c in conditions) else ""
            return ["Drehbewegung mit getragenem Zucker-Item ("+", ".join(items)+"); "+time_label+" und Drehrichtung bestimmen die Form."+note]
    summaries=[]
    seen=set()
    for c in conditions:
        desc=condition_text(c)
        desc=re.sub(r"; Form-ID \d+ erforderlich","",desc)
        desc=re.sub(r"; Formbedingung:.*$","",desc)
        if desc not in seen:
            seen.add(desc)
            summaries.append(desc)
    return summaries

def small_evolution_image(member, styles):
    """Kleines Nationaldex-Bild für einen Knoten im Entwicklungszweig."""
    number = int(member.get("national_dex_number", 0) or 0)
    path = ROOT / "assets" / "pokemon" / "small" / f"{number:03d}.png"
    if not path.is_file():
        return Paragraph("–", styles["TinyDex"])
    image = Image(str(path), width=13*mm, height=13*mm, kind="proportional")
    image.hAlign = "CENTER"
    return image

def evolution_branch_table(ev, styles):
    """Zeigt jede tatsächliche Entwicklungsverbindung mit kleinen Pokémon-Bildern."""
    members = ev.get("members", {})
    rows = []
    for edge in ev.get("edges", []):
        source = members.get(edge.get("from"), {})
        target = members.get(edge.get("to"), {})
        source_name = source.get("names", {}).get("de", "?")
        target_name = target.get("names", {}).get("de", "?")
        condition = condition_text(edge.get("condition", {}))
        rows.append([small_evolution_image(source, styles), Paragraph(esc(source_name), styles["TinyDex"]), Paragraph("→", styles["SmallDex"]), small_evolution_image(target, styles), Paragraph(esc(target_name), styles["TinyDex"]), Paragraph(esc(condition), styles["TinyDex"])])
    if not rows:
        return None
    table = Table(rows, colWidths=[15*mm,25*mm,7*mm,15*mm,25*mm,99*mm], hAlign="LEFT")
    table.setStyle(TableStyle([
        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("ALIGN",(0,0),(0,-1),"CENTER"),
        ("ALIGN",(2,0),(3,-1),"CENTER"),
        ("LINEBELOW",(0,0),(-1,-2),0.25,colors.HexColor("#c8ced8")),
        # 13-mm-Bilder benötigen in den 15-mm-Bildspalten 1-mm-Innenabstand.
        ("LEFTPADDING",(0,0),(-1,-1),1),
        ("RIGHTPADDING",(0,0),(-1,-1),1),
        ("TOPPADDING",(0,0),(-1,-1),2),
        ("BOTTOMPADDING",(0,0),(-1,-1),2)
    ]))
    return table

def image_for_entry(e):
    ref=e.get("image") or {}
    rel=ref.get("path")
    if rel:
        return ROOT/rel
    n=int(e.get("national_dex_number",0))
    return IMAGES/f"{n:03d}.png"

def artwork_for_entry(e):
    source=image_for_entry(e)
    THUMBNAILS.mkdir(parents=True,exist_ok=True)
    thumb=THUMBNAILS/(source.stem+".jpg")
    if not thumb.exists():
        with PILImage.open(source) as original:
            rgba=original.convert("RGBA")
            rgba.thumbnail((480,480),PILImage.Resampling.LANCZOS)
            background=PILImage.new("RGB",rgba.size,"white")
            background.paste(rgba,mask=rgba.getchannel("A"))
            background.save(thumb,format="JPEG",quality=88,optimize=True)
    artwork=Image(str(thumb),width=34*mm,height=34*mm,kind="proportional")
    artwork.hAlign="CENTER"
    return artwork

def footer(c,doc):
    if doc.page>1:
        c.saveState()
        w,h=A4
        c.setStrokeColor(colors.HexColor("#aab2bf"))
        c.line(12*mm,14*mm,w-12*mm,14*mm)
        c.setFont("Helvetica",7)
        c.setFillColor(colors.HexColor("#555555"))
        c.drawString(12*mm,9*mm,"Skadi's & Kilian's Pokédex")
        c.drawRightString(w-12*mm,9*mm,str(doc.page))
        c.restoreState()

class AlphabeticalTOC(TableOfContents):
    def wrap(self, availWidth, availHeight):
        def key(entry):
            name = entry[1].rsplit(' · #', 1)[0].casefold()
            name = name.replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')
            return unicodedata.normalize('NFKD', name)
        self._entries.sort(key=key)
        return super().wrap(availWidth, availHeight)

class DexDocTemplate(SimpleDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name == 'EntryDex':
            key = getattr(flowable, '_bookmarkName', None)
            title = getattr(flowable, '_tocTitle', None)
            if key and title:
                self.canv.bookmarkPage(key)
                self.notify('TOCEntry', (0, title, self.page, key))

def main():
    db=json.loads(DATA.read_text(encoding="utf-8"))
    entries=db.get("entries",[])
    if len(entries)!=826:
        raise ValueError(f"Erwartet 826 Einträge, gefunden {len(entries)}")
    moves_total=sum(len(e.get("level_up_moves",[])) for e in entries)
    if moves_total!=11978:
        raise ValueError(f"Erwartet 11.978 Level-up-Attacken, gefunden {moves_total}")
    image_count=sum(1 for e in entries if image_for_entry(e).is_file())
    if image_count!=len(entries):
        raise ValueError(f"Für {len(entries)-image_count} Formeinträge fehlt das zugeordnete Bild; PDF wird nicht als vollständig ausgegeben.")

    pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
    evol_by_species=load_evolutions()

    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CoverDex",parent=styles["Title"],fontSize=25,leading=30,alignment=TA_CENTER,textColor=colors.HexColor("#17233d")))
    styles.add(ParagraphStyle(name="EntryDex",parent=styles["Heading1"],fontSize=14,leading=17,spaceAfter=3,textColor=colors.HexColor("#17233d")))
    styles.add(ParagraphStyle(name="SmallDex",parent=styles["BodyText"],fontSize=7.5,leading=9))
    styles.add(ParagraphStyle(name="TinyDex",parent=styles["BodyText"],fontSize=6.5,leading=7.5))
    styles.add(ParagraphStyle(name="JpDex",parent=styles["BodyText"],fontName="HeiseiKakuGo-W5",fontSize=7.5,leading=9))
    styles.add(ParagraphStyle(name="TOCTitleDex",parent=styles["Heading1"],fontSize=20,leading=24,spaceAfter=7*mm))
    styles.add(ParagraphStyle(name="TOCEntry0",parent=styles["Normal"],fontName="Helvetica",fontSize=8.5,leading=11,leftIndent=0,firstLineIndent=0,spaceBefore=1.5))

    toc = AlphabeticalTOC()
    toc.levelStyles = [styles['TOCEntry0']]

    story=[
        Spacer(1,43*mm),
        Paragraph("Skadi's &amp; Kilian's<br/>POKÉDEX",styles["CoverDex"]),
        Spacer(1,8*mm),
        Paragraph("Pokémon Karmesin &amp; Purpur · vollständiger Datenbestand",ParagraphStyle(name="SubDex",parent=styles["BodyText"],alignment=TA_CENTER,fontSize=10)),
        Spacer(1,15*mm),
        Paragraph(f"826 Formeinträge · {db.get('counts',{}).get('unique_species',733)} Pokémon-Arten · {moves_total:,} Level-up-Attacken".replace(",","."),ParagraphStyle(name="StatsDex",parent=styles["BodyText"],alignment=TA_CENTER,fontSize=11)),
        Spacer(1,10*mm),
        Paragraph("Mit deutschen Pokédex-Texten, japanischer Originalschrift, Erwerbsinformationen, Entwicklungswegen, Bildern und Level-up-Attacken.",styles["SmallDex"]),
        PageBreak(),
        Paragraph('Inhaltsverzeichnis',styles['TOCTitleDex']),
        toc,
        PageBreak()
    ]

    for idx,e in enumerate(entries,1):
        names=e.get("names",{})
        n=int(e.get("national_dex_number",0))
        moves=e.get("level_up_moves",[])
        de=names.get("de") or e.get("entry_name") or f"Pokémon {n}"
        ja=names.get("ja","")
        en=names.get("en","")
        dex=" · ".join(f"{x.get('dex')} #{int(x.get('number',0)):03d}" for x in e.get("regional_dex",[])) or "–"
        types=" / ".join(TYPE_DE.get(t,t) for t in e.get("types",[])) or "–"

        heading = Paragraph(f"#{n:03d} · {esc(de)}",styles["EntryDex"])
        heading._bookmarkName = f"dex-entry-{idx}"
        heading._tocTitle = f"{esc(de)} · #{n:03d}"
        story.append(heading)
        story.extend([artwork_for_entry(e),Spacer(1,1.5*mm)])
        story.extend([
            Paragraph(f"Deutsch: {esc(de)}　|　{jp('日本語')}: {jp(ja)}　|　English: {esc(en)}",styles["SmallDex"]),
            Paragraph(f"Regionaldex: {esc(dex)}　|　Typ: {esc(types)}",styles["SmallDex"]),
            Spacer(1,2*mm),
            Paragraph("<b>Pokédex:</b> "+esc(e.get("description_de") or "Keine Beschreibung hinterlegt."),styles["SmallDex"]),
            Paragraph("<b>Erwerb:</b> "+esc(e.get("acquisition",{}).get("category","nicht klassifiziert"))+" – "+esc(e.get("acquisition",{}).get("details","")),styles["TinyDex"])
        ])

        ev=evol_by_species.get(e.get("evolution_ref",{}).get("species_id"))
        if ev:
            story.append(Paragraph("<b>Entwicklungszweige:</b>",styles["SmallDex"]))
            branch_table=evolution_branch_table(ev,styles)
            if branch_table is not None:
                story.append(branch_table)
        else:
            story.append(Paragraph("<b>Entwicklung:</b> Keine Entwicklungsdaten zugeordnet.",styles["TinyDex"]))

        story.extend([Spacer(1,2*mm),Paragraph(f"<b>Level-up-Attacken ({len(moves)}):</b>",styles["SmallDex"])])
        rows=[["Level","Attacke",Paragraph(jp("日本語"),styles["JpDex"]),"Typ","Stärke","AP"]]
        for m in moves:
            nm=m.get("name",{})
            typ=m.get("type",{})
            rows.append([
                str(m.get("level","–")),
                esc(nm.get("de","–")),
                Paragraph(jp(nm.get("ja","–")),styles["JpDex"]),
                esc(typ.get("de","–")),
                "–" if m.get("power") is None else str(m.get("power")),
                str(m.get("pp","–"))
            ])
        t=Table(rows,colWidths=[13*mm,39*mm,39*mm,27*mm,19*mm,14*mm],repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e8edf5")),
            ("GRID",(0,0),(-1,-1),.25,colors.HexColor("#9aa3b2")),
            ("FONTSIZE",(0,0),(-1,-1),6.5),
            ("LEADING",(0,0),(-1,-1),7.5),
            ("VALIGN",(0,0),(-1,-1),"TOP"),
            ("LEFTPADDING",(0,0),(-1,-1),3),
            ("RIGHTPADDING",(0,0),(-1,-1),3),
            ("TOPPADDING",(0,0),(-1,-1),1.5),
            ("BOTTOMPADDING",(0,0),(-1,-1),1.5)
        ]))
        story.append(t)
        if idx<len(entries):
            story.append(PageBreak())

    OUT.parent.mkdir(parents=True,exist_ok=True)
    doc = DexDocTemplate(str(OUT),pagesize=A4,leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=19*mm,title="Skadi's & Kilian's Pokédex")
    doc.multiBuild(story,onFirstPage=footer,onLaterPages=footer)
    print(f"PDF erstellt: {OUT}; 826 Einträge; {moves_total} Attacken; Entwicklungsdaten zu {len(evol_by_species)} Arten; Bilder für {image_count} Einträge geladen")

if __name__=="__main__":
    main()
