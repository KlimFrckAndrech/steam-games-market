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
                p.paragraph_format.line_spacing = 1.0; p.paragraph_format.first_line_indent = Cm(0); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                for r in p.runs: r.font.size = Pt(11); r.font.name = "Times New Roman"
# --- рисунки, подписи, таблицы, код ---
from docx.shared import Pt as _Pt
from docx.enum.text import WD_BREAK
import copy
def nofirst(p):
    p.paragraph_format.first_line_indent = Cm(0)
for i_, p in enumerate(list(d.paragraphs)):
    t = p.text.strip()
    m = re.match(r"\[\[FIGURE:(.+?)\|(.+?)\]\]$", t)
    if m:
        for r in list(p.runs): r._r.getparent().remove(r._r)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER; nofirst(p); p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(os.path.join(HERE, m.group(1)), width=Cm(15))
        cap = copy.deepcopy(p._p); p._p.addnext(cap)
        from docx.text.paragraph import Paragraph
        cp = Paragraph(cap, p._parent)
        for r in list(cp.runs): r._r.getparent().remove(r._r)
        cp.add_run(m.group(2)); cp.paragraph_format.keep_with_next = False
        for r in cp.runs: r.font.size = Pt(12); r.font.name = "Times New Roman"
    elif re.match(r"^(Таблица|Листинг) \d+$", t):
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT; nofirst(p); p.paragraph_format.keep_with_next = True
        for r in p.runs:
            rpr = r._r.get_or_add_rPr(); sp = OxmlElement("w:spacing"); sp.set(qn("w:val"), "40"); rpr.append(sp)
        nxt = p._p.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            q = Paragraph(nxt, p._parent) if "Paragraph" in globals() else None
    elif t.startswith("Источник:"):
        nofirst(p)
# заголовки таблиц/листингов: следующий абзац по центру, полужирный
from docx.text.paragraph import Paragraph
ps = d.paragraphs
for k, p in enumerate(ps[:-1]):
    if re.match(r"^(Таблица|Листинг) \d+$", p.text.strip()):
        q = ps[k + 1]; q.alignment = WD_ALIGN_PARAGRAPH.CENTER; nofirst(q); q.paragraph_format.keep_with_next = True
        for r in q.runs: r.font.bold = True
for sid in ("SourceCode", "VerbatimChar"):
    if sid in BY_ID:
        st_ = BY_ID[sid]; st_.font.name = "Courier New"; st_.font.size = Pt(10)
        if sid == "SourceCode": st_.paragraph_format.line_spacing = 1.0; st_.paragraph_format.first_line_indent = Cm(0)
for p_ in d.paragraphs:
    if p_.style.style_id == "SourceCode":
        p_.alignment = WD_ALIGN_PARAGRAPH.LEFT; p_.paragraph_format.first_line_indent = Cm(0); p_.paragraph_format.line_spacing = 1.0
for t in d.tables:
    tblPr = t._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
        x = OxmlElement(f"w:{e}"); x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:color"), "000000"); b.append(x)
    tblPr.append(b)
    for c in t.rows[0].cells:
        for p in c.paragraphs:
            for r in p.runs: r.font.bold = True
sec = d.sections[0]
for a in ("left_margin", "right_margin", "top_margin", "bottom_margin"): setattr(sec, a, Cm(2))
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = fp.add_run(); run.font.name = "Times New Roman"; run.font.size = Pt(12)
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind)
    else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
    run._r.append(e)
# --- титульный лист и содержание ---
if True:
    first = d.element.body[0]
    def brk():
        p = OxmlElement("w:p"); r = OxmlElement("w:r"); b = OxmlElement("w:br"); b.set(qn("w:type"), "page"); r.append(b); p.append(r); return p
    # разрыв страницы + содержание
    def brk():
        p = OxmlElement("w:p"); r = OxmlElement("w:r"); b = OxmlElement("w:br"); b.set(qn("w:type"), "page"); r.append(b); p.append(r); return p
    hp = OxmlElement("w:p"); ppr = OxmlElement("w:pPr"); jc = OxmlElement("w:jc"); jc.set(qn("w:val"), "center"); ppr.append(jc); hp.append(ppr)
    hr = OxmlElement("w:r"); rpr = OxmlElement("w:rPr"); bb = OxmlElement("w:b"); rpr.append(bb)
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "32"); rpr.append(sz); hr.append(rpr)
    ht = OxmlElement("w:t"); ht.text = "СОДЕРЖАНИЕ"; hr.append(ht); hp.append(hr); first.addprevious(hp)
    fp_ = OxmlElement("w:p"); fr = OxmlElement("w:r")
    for kind, txt in (("begin", None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ("separate", None), ("end", None)):
        if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind)
        else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        fr.append(e)
    tx = OxmlElement("w:t"); tx.text = "Нажмите F9 или откройте документ в Word и согласитесь на обновление полей, чтобы появилось содержание."
    fr.insert(3, tx); fp_.append(fr); first.addprevious(fp_)
    sec.different_first_page_header_footer = True
    st = d.settings.element; uf = OxmlElement("w:updateFields"); uf.set(qn("w:val"), "true"); st.append(uf)
d.save(final); os.remove(raw)
words = len(re.sub(r"<!--.*?-->", "", text, flags=re.S).split())
print(f"OK: {final} (слов в тексте: {words})")
