# -*- coding: utf-8 -*-
"""Minimal markdown -> institutional DOCX renderer (+ PDF via LibreOffice)."""
import os, re, subprocess
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "00_READ_ME", "brand", "logo-euroafrica.jpg")
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
NAVY = RGBColor(0x0E, 0x2A, 0x47); BLUE = RGBColor(0x2B, 0x63, 0xC6); GREEN = RGBColor(0x6F, 0xAE, 0x3B)
GREY = RGBColor(0x5B, 0x67, 0x70); GOLD = RGBColor(0xC8, 0xA2, 0x4A)
HEX = {"navy": "0E2A47", "blue": "2B63C6", "green": "6FAE3B", "sand": "F4F1EA", "gold": "C8A24A", "light": "EEF3FB"}
BODY = "Calibri"; HEAD = "Cambria"

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), hexcol); tcPr.append(s)

def cell_margins(table, top=60, bottom=60, left=90, right=90):
    tblPr = table._tbl.tblPr; m = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        e = OxmlElement(f"w:{k}"); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); m.append(e)
    tblPr.append(m)

def full_width(table, widths_cm=None, total_cm=16.6):
    tblPr = table._tbl.tblPr
    for e in tblPr.findall(qn("w:tblW")): tblPr.remove(e)
    w = OxmlElement("w:tblW"); w.set(qn("w:w"), "5000"); w.set(qn("w:type"), "pct"); tblPr.append(w)
    n = len(table.columns)
    if not widths_cm: widths_cm = [total_cm / n] * n
    sc = total_cm / sum(widths_cm); widths_cm = [x * sc for x in widths_cm]
    grid = table._tbl.tblGrid
    for i, gc in enumerate(grid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths_cm[i] * 567)))
    for row in table.rows:
        for i, c in enumerate(row.cells):
            c.width = Cm(widths_cm[i])

def borders(table, color="D0D5DB", sz=4):
    tblPr = table._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), str(sz)); e.set(qn("w:color"), color); b.append(e)
    tblPr.append(b)

def add_runs(p, text, size=None, color=None, bold=None, font=None):
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|\[\[[A-ZÁÉÍÓÚ ]+\]\])", text)
    for part in parts:
        if not part: continue
        if part.startswith("**"):
            r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("[["):
            tag = part[2:-2]; r = p.add_run(f" {tag} "); r.bold = True; r.font.size = Pt(7.5)
            r.font.color.rgb = RGBColor(255, 255, 255)
            col = {"HECHO": "2B63C6", "VERIFICADO": "2B63C6", "HIPÓTESIS": "C8A24A", "PROPUESTA": "6FAE3B", "OBJETIVO": "0E2A47",
                   "PENDIENTE": "B04A3A", "DECISIÓN": "0E2A47", "REVISIÓN LEGAL": "B04A3A"}.get(tag, "5B6770")
            rPr = r._r.get_or_add_rPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), col); rPr.append(sh)
            continue
        elif part.startswith("*") and len(part) > 2:
            r = p.add_run(part[1:-1]); r.italic = True
        else:
            r = p.add_run(part)
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
        if bold: r.bold = True
        if font: r.font.name = font
    return p

class Doc:
    def __init__(self, title, subtitle="", lang="es", audience="", status="Documento de trabajo · versión 1.0 · diciembre 2026", landscape=False):
        self.d = Document(); self.title = title; self.lang = lang
        st = self.d.styles["Normal"]; st.font.name = BODY; st.font.size = Pt(10.5)
        st.element.rPr.rFonts.set(qn("w:eastAsia"), BODY)
        st.paragraph_format.space_after = Pt(5); st.paragraph_format.line_spacing = 1.12
        for lvl, (sz, col) in {1: (20, NAVY), 2: (14, BLUE), 3: (11.5, NAVY)}.items():
            h = self.d.styles[f"Heading {lvl}"]; h.font.name = HEAD; h.font.size = Pt(sz); h.font.color.rgb = col; h.font.bold = True
            h.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
            rf = h.element.rPr.rFonts; rf.set(qn("w:ascii"), HEAD); rf.set(qn("w:hAnsi"), HEAD)
            h.paragraph_format.space_before = Pt(14 if lvl == 1 else 10); h.paragraph_format.space_after = Pt(6)
            h.paragraph_format.keep_with_next = True
        sec = self.d.sections[0]
        if landscape:
            sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
        sec.page_width = Cm(21.0) if not landscape else Cm(29.7); sec.page_height = Cm(29.7) if not landscape else Cm(21.0)
        sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(1.8)
        sec.different_first_page_header_footer = True
        self.textw = (29.7 if landscape else 21.0) - 4.4
        self._header_footer(sec, status)
        self.subtitle, self.audience, self.status = subtitle, audience, status

    def _header_footer(self, sec, status):
        hp = sec.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        add_runs(hp, f"EUROAFRICA BRIDGE 2027–2030  ·  {self.title}", size=8, color=GREY)
        fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_runs(fp, "Fundación EuroÁfrica  ·  " + status + "  ·  pág. ", size=8, color=GREY)
        r = fp.add_run(); r.font.size = Pt(8)
        for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
            if t:
                f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), t); r._r.append(f)
            else:
                it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; r._r.append(it)

    def cover(self, kicker="EUROAFRICA BRIDGE 2027–2030", tags=None):
        d = self.d
        t = d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.cell(0, 0); shade(c, HEX["navy"]); cell_margins(t, 400, 400, 500, 500); full_width(t, None, self.textw)
        p = c.paragraphs[0]; add_runs(p, kicker, size=11, color=RGBColor(0xC8, 0xA2, 0x4A), bold=True)
        p = c.add_paragraph(); add_runs(p, self.title, size=28, color=RGBColor(255, 255, 255), bold=True, font=HEAD)
        if self.subtitle:
            p = c.add_paragraph(); add_runs(p, self.subtitle, size=13, color=RGBColor(0xDD, 0xE6, 0xF2))
        p = c.add_paragraph(); add_runs(p, "Del corredor de mercancías al corredor de talento, conocimiento, innovación y prosperidad compartida"
                                         if self.lang == "es" else
                                         ("Du corridor de marchandises au corridor de talents, de savoir, d'innovation et de prospérité partagée"
                                          if self.lang == "fr" else "From a corridor of goods to a corridor of talent, knowledge, innovation and shared prosperity"),
                                         size=10.5, color=RGBColor(0xA9, 0xD1, 0x8A))
        d.add_paragraph()
        if os.path.exists(LOGO):
            p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(LOGO, height=Cm(5.2))
        d.add_paragraph()
        meta = [("Entidad promotora", "Fundación EuroÁfrica · Palma (España) · n.º registro 2479JUS"),
                ("Estado", self.status)]
        if self.audience: meta.insert(1, ("Destinatarios" if self.lang == "es" else ("Destinataires" if self.lang == "fr" else "Audience"), self.audience))
        meta.append(("Aviso" if self.lang == "es" else ("Avertissement" if self.lang == "fr" else "Notice"),
                     "Ninguna institución mencionada ha confirmado su participación salvo indicación expresa. Los socios citados son potenciales."
                     if self.lang == "es" else ("Aucune institution citée n'a confirmé sa participation sauf mention expresse. Les partenaires cités sont potentiels."
                     if self.lang == "fr" else "No institution named has confirmed participation unless expressly stated. Partners listed are prospective.")))
        self.kv(meta)
        if tags:
            p = d.add_paragraph(); [add_runs(p, f"[[{t}]] ") for t in tags]
        self.pagebreak()

    def kv(self, rows, w=(4.5, 12.1)):
        t = self.d.add_table(rows=0, cols=2); borders(t); cell_margins(t)
        for k, v in rows:
            r = t.add_row().cells; shade(r[0], HEX["sand"])
            add_runs(r[0].paragraphs[0], k, size=9, color=NAVY, bold=True); add_runs(r[1].paragraphs[0], v, size=9.5)
        full_width(t, list(w), self.textw)
        self.d.add_paragraph()

    def table(self, rows, header=True, widths=None, size=8.8, head_col="navy"):
        ncol = max(len(r) for r in rows)
        t = self.d.add_table(rows=0, cols=ncol); borders(t); cell_margins(t, 40, 40, 70, 70)
        for i, row in enumerate(rows):
            cells = t.add_row().cells
            for j in range(ncol):
                txt = str(row[j]) if j < len(row) else ""
                p = cells[j].paragraphs[0]
                for k, line in enumerate(txt.split("\n")):
                    if k: p = cells[j].add_paragraph()
                    p.paragraph_format.space_after = Pt(1)
                    if i == 0 and header:
                        add_runs(p, line, size=size, color=RGBColor(255, 255, 255), bold=True)
                    else:
                        add_runs(p, line, size=size)
                if i == 0 and header: shade(cells[j], HEX[head_col])
                elif i % 2 == 0: shade(cells[j], "F7F8FA")
                if widths: cells[j].width = Cm(widths[j])
        full_width(t, widths, self.textw)
        if header:
            trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)
        return t

    def callout(self, text, col="light", title=None):
        t = self.d.add_table(rows=1, cols=1); c = t.cell(0, 0); shade(c, HEX[col]); cell_margins(t, 120, 120, 180, 180)
        full_width(t, None, self.textw)
        p = c.paragraphs[0]
        if title: add_runs(p, title, size=10, color=NAVY, bold=True); p = c.add_paragraph()
        for k, line in enumerate(text.split("\n")):
            if k: p = c.add_paragraph()
            add_runs(p, line, size=9.8, color=NAVY if col != "navy" else RGBColor(255, 255, 255))
        self.d.add_paragraph().paragraph_format.space_after = Pt(2)

    def image(self, path, width=16):
        p = self.d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(path, width=Cm(width))

    def pagebreak(self):
        self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def md(self, text):
        """Render light markdown."""
        lines = text.strip("\n").split("\n"); i = 0
        while i < len(lines):
            ln = lines[i].rstrip()
            if not ln.strip(): i += 1; continue
            if ln.startswith("|"):
                rows = []
                while i < len(lines) and lines[i].startswith("|"):
                    cells = [c.strip().replace("<br>", "\n") for c in lines[i].strip().strip("|").split("|")]
                    if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells): rows.append(cells)
                    i += 1
                self.table(rows); continue
            if ln.startswith(">"):
                buf = []
                while i < len(lines) and lines[i].startswith(">"):
                    buf.append(lines[i][1:].strip()); i += 1
                title = None
                if buf and buf[0].startswith("!"): title = buf.pop(0)[1:].strip()
                self.callout("\n".join(buf), title=title); continue
            if ln == "---": self.pagebreak()
            elif ln.startswith("!["):
                key = ln[2:ln.index("]")]; w = 16
                m = re.search(r"\((\d+)\)", ln)
                if m: w = int(m.group(1))
                self.image(os.path.join(IMG, key), w)
            elif ln.startswith("### "): self.d.add_heading(ln[4:], 3)
            elif ln.startswith("## "): self.d.add_heading(ln[3:], 2)
            elif ln.startswith("# "): self.d.add_heading(ln[2:], 1)
            elif re.match(r"^\s*[-•] ", ln):
                lvl = 1 if ln.startswith("  ") else 0
                p = self.d.add_paragraph(style="List Bullet 2" if lvl else "List Bullet"); add_runs(p, ln.strip()[2:])
                p.paragraph_format.space_after = Pt(2)
            elif re.match(r"^\d+\. ", ln):
                p = self.d.add_paragraph(style="List Number"); add_runs(p, re.sub(r"^\d+\. ", "", ln))
                p.paragraph_format.space_after = Pt(2)
            else:
                p = self.d.add_paragraph(); add_runs(p, ln)
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            i += 1

    def save(self, path, pdf=True):
        os.makedirs(os.path.dirname(path), exist_ok=True); self.d.save(path)
        if pdf: to_pdf(path)
        return path

def to_pdf(path):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(path), path],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
