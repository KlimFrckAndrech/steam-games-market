#!/usr/bin/env python3
"""Сборка пояснительной записки: report/chapters/*.md -> report/build/zapiska.docx"""
import glob, os, re, subprocess, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build"); os.makedirs(OUT, exist_ok=True)
SRC = sorted(glob.glob(os.path.join(HERE, "chapters", "*.md")))
raw = os.path.join(OUT, "raw.docx"); final = os.path.join(OUT, "zapiska.docx")

text = "\n\n".join(open(f, encoding="utf-8").read().strip() for f in SRC)
text = re.sub(r"_Раздел не написан\._", "", text)
md = os.path.join(OUT, "all.md"); open(md, "w", encoding="utf-8").write(text)
subprocess.run(["pandoc", md, "-f", "markdown+pipe_tables", "-o", raw, "--resource-path", HERE], check=True)

d = Document(raw)
def font(style, size, bold=False, caps=False):
    style.font.name = "Times New Roman"; style.font.size = Pt(size); style.font.bold = bold
    style.font.all_caps = caps; style.font.italic = False
    from docx.shared import RGBColor; style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
    if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), "Times New Roman")
def para(style, align, indent=True):
    pf = style.paragraph_format; pf.line_spacing = 1.5; pf.space_before = Pt(0); pf.space_after = Pt(0)
    pf.alignment = align; pf.first_line_indent = Cm(1) if indent else None
BY_ID = {s.style_id: s for s in d.styles}
for sid in ("Normal", "BodyText", "FirstParagraph", "Compact"):
    if sid in BY_ID:
        s = BY_ID[sid]; font(s, 14); para(s, WD_ALIGN_PARAGRAPH.JUSTIFY)
for sid, size, caps, brk in (("Heading1", 16, True, True), ("Heading2", 14, False, False)):
    s = BY_ID[sid]; font(s, size, True, caps); para(s, WD_ALIGN_PARAGRAPH.LEFT)
    s.paragraph_format.page_break_before = brk; s.paragraph_format.keep_with_next = True
    if not brk: s.paragraph_format.space_before = Pt(21); s.paragraph_format.space_after = Pt(21)
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.line_spacing = 1.0; p.paragraph_format.first_line_indent = None
                for r in p.runs: r.font.size = Pt(11); r.font.name = "Times New Roman"
sec = d.sections[0]
for a in ("left_margin", "right_margin", "top_margin", "bottom_margin"): setattr(sec, a, Cm(2))
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = fp.add_run(); run.font.name = "Times New Roman"; run.font.size = Pt(12)
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind)
    else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
    run._r.append(e)
d.save(final); os.remove(raw)
words = len(re.sub(r"<!--.*?-->", "", text, flags=re.S).split())
print(f"OK: {final} (слов в тексте: {words})")
