#!/usr/bin/env python3
"""Build the complete Pokédex PDF from the canonical JSON database."""
import json, html
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"scarlet_violet_playable_pokemon.json"
OUT=ROOT/"output"/"Skadis_Kilians_Pokedex.pdf"
TYPE_DE={"Bug":"Käfer","Dark":"Unlicht","Dragon":"Drache","Electric":"Elektro","Fairy":"Fee","Fighting":"Kampf","Fire":"Feuer","Flying":"Flug","Ghost":"Geist","Grass":"Pflanze","Ground":"Boden","Ice":"Eis","Normal":"Normal","Poison":"Gift","Psychic":"Psycho","Rock":"Gestein","Steel":"Stahl","Water":"Wasser"}
def esc(x): return html.escape(str(x if x is not None else "–"))
def footer(c,doc):
    if doc.page>1:
        c.saveState(); w,h=A4
        c.setStrokeColor(colors.HexColor("#aab2bf")); c.line(12*mm,14*mm,w-12*mm,14*mm)
        c.setFont("Helvetica",7); c.setFillColor(colors.HexColor("#555555"))
        c.drawString(12*mm,9*mm,"Skadi's & Kilian's Pokédex"); c.drawRightString(w-12*mm,9*mm,str(doc.page)); c.restoreState()
def main():
    db=json.loads(DATA.read_text(encoding="utf-8")); entries=db.get("entries",[])
    if len(entries)!=826: raise ValueError(f"Erwartet 826 Formeinträge, gefunden {len(entries)}")
    moves_total=0; seen=set()
    for i,e in enumerate(entries,1):
        k=(e.get("national_dex_number"),e.get("entry_name"))
        if k in seen: raise ValueError(f"Doppelter Eintrag: {k}")
        seen.add(k)
        for f in ("names","description_de","acquisition","level_up_moves"):
            if f not in e: raise ValueError(f"Eintrag {i}: Feld {f} fehlt")
        for m in e["level_up_moves"]:
            if not all(x in m for x in ("level","name","type","power","pp")): raise ValueError(f"Eintrag {i}: unvollständige Attacke")
        moves_total+=len(e["level_up_moves"])
    if moves_total!=11978: raise ValueError(f"Erwartet 11.978 Level-up-Attacken, gefunden {moves_total}; PDF wird nicht als vollständig ausgegeben.")
    pdfmetrics.registerFont(UnicodeCIDFont("HeiseiKakuGo-W5"))
    s=getSampleStyleSheet()
    s.add(ParagraphStyle(name="CoverDex",parent=s["Title"],fontSize=25,leading=30,alignment=1,textColor=colors.HexColor("#17233d")))
    s.add(ParagraphStyle(name="EntryDex",parent=s["Heading1"],fontSize=14,leading=17,spaceAfter=3,textColor=colors.HexColor("#17233d")))
    s.add(ParagraphStyle(name="SmallDex",parent=s["BodyText"],fontSize=7.5,leading=9))
    s.add(ParagraphStyle(name="TinyDex",parent=s["BodyText"],fontSize=6.5,leading=7.5))
    s.add(ParagraphStyle(name="JpDex",parent=s["BodyText"],fontName="HeiseiKakuGo-W5",fontSize=7.5,leading=9))
    story=[Spacer(1,43*mm),Paragraph("Skadi's &amp; Kilian's<br/>POKÉDEX",s["CoverDex"]),Spacer(1,8*mm),
      Paragraph("Pokémon Karmesin &amp; Purpur · vollständiger Datenbestand",ParagraphStyle(name="SubDex",parent=s["BodyText"],alignment=1,fontSize=10)),
      Spacer(1,15*mm),Paragraph(f"{len(entries)} Formeinträge · {db.get('counts',{}).get('unique_species',733)} Pokémon-Arten · {moves_total:,} Level-up-Attacken".replace(",","."),ParagraphStyle(name="StatsDex",parent=s["BodyText"],alignment=1,fontSize=11)),
      Spacer(1,10*mm),Paragraph("Datenquelle: data/scarlet_violet_playable_pokemon.json. Deutsche Pokédex-Beschreibungen, Erwerbsinformationen, Regionaldex-Zuordnungen sowie Level-up-Attacken mit deutschen und japanischen Namen.",s["SmallDex"]),PageBreak()]
    for i,e in enumerate(entries,1):
        n=int(e.get("national_dex_number",0)); names=e.get("names",{}); moves=e.get("level_up_moves",[])
        de=names.get("de") or e.get("entry_name") or f"Pokémon {n}"
        dex=" · ".join(f"{x.get('dex')} #{int(x.get('number',0)):03d}" for x in e.get("regional_dex",[])) or "–"
        types=" / ".join(TYPE_DE.get(t,t) for t in e.get("types",[])) or "–"
        story.extend([Paragraph(f"#{n:03d} · {esc(de)}",s["EntryDex"]),
          Paragraph(f"Deutsch: {esc(de)}　|　日本語: <font name='HeiseiKakuGo-W5'>{esc(names.get('ja',''))}</font>　|　English: {esc(names.get('en',''))}",s["SmallDex"]),
          Paragraph(f"Regionaldex: {esc(dex)}　|　Typ: {esc(types)}",s["SmallDex"]),
          Paragraph("<b>Pokédex:</b> "+esc(e.get("description_de") or "Keine Beschreibung hinterlegt."),s["SmallDex"]),
          Paragraph("<b>Erwerb:</b> "+esc(e.get("acquisition",{}).get("category","nicht klassifiziert"))+" – "+esc(e.get("acquisition",{}).get("details","")),s["TinyDex"]),
          Paragraph(f"<b>Level-up-Attacken ({len(moves)}):</b>",s["SmallDex"])])
        rows=[["Level","Attacke","Japanisch","Typ","Stärke","AP"]]
        for m in moves:
            nm=m.get("name",{}); typ=m.get("type",{})
            rows.append([str(m.get("level","–")),esc(nm.get("de","–")),Paragraph(esc(nm.get("ja","–")),s["JpDex"]),esc(typ.get("de","–")),"–" if m.get("power") is None else str(m.get("power")),str(m.get("pp","–"))])
        t=Table(rows,colWidths=[13*mm,39*mm,39*mm,27*mm,19*mm,14*mm],repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#e8edf5")),("GRID",(0,0),(-1,-1),.25,colors.HexColor("#9aa3b2")),("FONTSIZE",(0,0),(-1,-1),6.5),("LEADING",(0,0),(-1,-1),7.5),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),1.5),("BOTTOMPADDING",(0,0),(-1,-1),1.5)]))
        story.append(t)
        if i<len(entries): story.append(PageBreak())
    OUT.parent.mkdir(exist_ok=True)
    SimpleDocTemplate(str(OUT),pagesize=A4,leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=19*mm,title="Skadi's & Kilian's Pokédex").build(story,onFirstPage=footer,onLaterPages=footer)
    print(f"PDF erstellt: {OUT}; {len(entries)} Formeinträge; 733 Arten; {moves_total} Attacken")
if __name__=="__main__": main()
