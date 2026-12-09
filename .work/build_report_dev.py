# -*- coding: utf-8 -*-
"""按模板生成 develop 版《开源软件质量分析报告》DOCX。"""
import sys
import pathlib

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from report_content_dev import BLOCKS  # noqa: E402

TEMPLATE = r"C:\Users\zxdyx\Desktop\文档模板-开源软件的质量分析报告文档(1).docx"
OUT = r"C:\Users\zxdyx\Desktop\github\Notes\.work\report\开源软件质量分析报告-小米便签Notes-develop.docx"

BODY_FONT = "宋体"
ASCII_FONT = "Times New Roman"
CODE_FONT = "Consolas"
TEXT_WIDTH_CM = 14.6

PPR_AFTER_SHD = (
    "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap", "w:overflowPunct",
    "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi", "w:adjustRightInd",
    "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing", "w:mirrorIndents",
    "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
    "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr",
    "w:sectPr", "w:pPrChange",
)


def set_run_font(run, name=BODY_FONT, ascii_name=ASCII_FONT, size=12, bold=None, color=None):
    run.font.name = ascii_name
    run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr, val in (("w:ascii", ascii_name), ("w:hAnsi", ascii_name),
                      ("w:eastAsia", name), ("w:cs", ascii_name)):
        rFonts.set(qn(attr), val)


def no_snap(p):
    pPr = p._p.get_or_add_pPr()
    el = OxmlElement("w:snapToGrid")
    el.set(qn("w:val"), "0")
    pPr.insert_element_before(el, "w:spacing", "w:ind", "w:jc", "w:rPr", "w:sectPr")


def add_para(doc, text="", style=None, size=12, bold=False, align=None,
             first_line=True, line_spacing=1.5, before=0, after=0,
             font=BODY_FONT, ascii_font=ASCII_FONT, keep_next=False):
    p = doc.add_paragraph(style=style)
    no_snap(p)
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line_spacing:
        pf.line_spacing = line_spacing
    if first_line and style is None:
        pf.first_line_indent = Pt(24)
    p.paragraph_format.widow_control = True
    if align is not None:
        p.alignment = align
    if keep_next:
        pf.keep_with_next = True
    if text:
        r = p.add_run(text)
        set_run_font(r, font, ascii_font, size, bold)
    return p


def shade_paragraph(p, fill):
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    pPr.insert_element_before(shd, *PPR_AFTER_SHD)


def add_left_border(p, color="BFBFBF", size=12):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), str(size))
    left.set(qn("w:space"), "6")
    left.set(qn("w:color"), color)
    pbdr.append(left)
    pPr.insert_element_before(pbdr, "w:shd", *PPR_AFTER_SHD)


def add_code(doc, text):
    p = doc.add_paragraph()
    no_snap(p)
    pf = p.paragraph_format
    pf.left_indent = Cm(0.5)
    pf.right_indent = Cm(0.3)
    pf.first_line_indent = Pt(0)
    pf.line_spacing = 1.0
    pf.space_before = Pt(3)
    pf.space_after = Pt(6)
    pf.keep_together = True
    shade_paragraph(p, "F2F2F2")
    add_left_border(p)
    for i, line in enumerate(text.split("\n")):
        if i:
            p.add_run().add_break()
        r = p.add_run(line if line else " ")
        set_run_font(r, BODY_FONT, CODE_FONT, 9)
    return p


def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "808080")
        borders.append(el)
    tblPr.insert_element_before(borders, "w:shd", "w:tblLayout", "w:tblCellMar",
                                "w:tblLook", "w:tblCaption", "w:tblDescription")


def set_table_margins(table, top=15, bottom=15, left=70, right=70):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.insert_element_before(mar, "w:tblLook", "w:tblCaption", "w:tblDescription")


def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def prevent_row_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def add_table(doc, caption, header, rows, widths_cm):
    add_para(doc, caption, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
             first_line=False, line_spacing=1.0, before=6, after=2, keep_next=True)
    keep_all = caption.startswith("表 5")
    table = doc.add_table(rows=1 + len(rows), cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    total = sum(widths_cm)
    widths_cm = [w * TEXT_WIDTH_CM / total for w in widths_cm]
    set_table_borders(table)
    set_table_margins(table)
    for i, w in enumerate(widths_cm):
        table.columns[i].width = Cm(w)
    hdr = table.rows[0]
    prevent_row_split(hdr)
    trPr = hdr._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    for i, text in enumerate(header):
        cell = hdr.cells[i]
        cell.width = Cm(widths_cm[i])
        shade_cell(cell, "D9E2F3")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        no_snap(p)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(str(text))
        set_run_font(r, BODY_FONT, ASCII_FONT, 9, True)
        if keep_all:
            p.paragraph_format.keep_with_next = True
    for ri, row in enumerate(rows):
        tr = table.rows[ri + 1]
        prevent_row_split(tr)
        for ci, text in enumerate(row):
            cell = tr.cells[ci]
            cell.width = Cm(widths_cm[ci])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            no_snap(p)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci != len(row) - 1 or len(row) >= 5 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            for k, part in enumerate(str(text).split("\n")):
                if k:
                    p.add_run().add_break()
                r = p.add_run(part)
                set_run_font(r, BODY_FONT, ASCII_FONT, 8.5)
            if (keep_all or len(rows) <= 8) and ri < len(rows) - 1:
                p.paragraph_format.keep_with_next = True
    sp = doc.add_paragraph()
    sp.paragraph_format.line_spacing = Pt(6)
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(0)
    return table


def add_figure(doc, path, caption, width_cm):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    add_para(doc, caption, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
             first_line=False, line_spacing=1.0, after=8)


def add_footer(doc):
    footer = doc.sections[0].footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("第 ")
    set_run_font(r1, BODY_FONT, ASCII_FONT, 9)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = "1"
    r.append(t)
    fld.append(r)
    p._p.append(fld)
    r2 = p.add_run(" 页")
    set_run_font(r2, BODY_FONT, ASCII_FONT, 9)


def main():
    doc = Document(TEMPLATE)
    body = doc.element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)

    sectPr = doc.sections[0]._sectPr
    grid = sectPr.find(qn("w:docGrid"))
    if grid is not None:
        grid.set(qn("w:type"), "default")

    add_footer(doc)

    tp = doc.add_paragraph()
    no_snap(tp)
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp.paragraph_format.space_before = Pt(6)
    tp.paragraph_format.space_after = Pt(10)
    tp.paragraph_format.line_spacing = 1.0
    tr = tp.add_run("开源软件质量分析报告")
    set_run_font(tr, "微软雅黑", "微软雅黑", 16, True)

    add_para(doc, "撰写人员：钟萱", size=12, align=WD_ALIGN_PARAGRAPH.CENTER,
             first_line=False, line_spacing=1.5, after=2)
    add_para(doc, "分析对象：MiCode Notes（小米便签，develop 35c22be）", size=12,
             align=WD_ALIGN_PARAGRAPH.CENTER, first_line=False,
             line_spacing=1.5, after=18)

    for block in BLOCKS:
        kind = block[0]
        if kind == "h2":
            p = doc.add_paragraph(style="Heading 2")
            no_snap(p)
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.keep_with_next = True
            set_run_font(p.add_run(block[1]), BODY_FONT, ASCII_FONT, 14, True, (0, 0, 0))
        elif kind == "h3":
            p = doc.add_paragraph(style="Heading 3")
            no_snap(p)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.keep_with_next = True
            set_run_font(p.add_run(block[1]), BODY_FONT, ASCII_FONT, 12, True, (0, 0, 0))
        elif kind == "p":
            add_para(doc, block[1], size=12, align=WD_ALIGN_PARAGRAPH.LEFT, after=0)
        elif kind == "code":
            add_code(doc, block[1])
        elif kind == "table":
            _, caption, header, rows, widths = block
            add_table(doc, caption, header, rows, widths)
        elif kind == "fig":
            _, path, caption, width = block
            add_figure(doc, path, caption, width)
        else:
            raise ValueError(kind)

    for para in doc.paragraphs:
        if para.text.startswith("综合两类证据"):
            para.paragraph_format.keep_together = True
            para.paragraph_format.keep_with_next = True

    pathlib.Path(OUT).parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
