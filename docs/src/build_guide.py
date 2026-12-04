"""Build README.md, the Word guide and the PDF guide from content.py.

From the repo folder (Windows with Microsoft Word installed):
    python docs/src/build_guide.py
  -> README.md, docs/MAC-GUIDE.th.docx, docs/MAC-GUIDE.th.pdf
Needs: pip install python-docx. Pictures come from docs/img (make_images.py draws them).
"""
import re
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from content import BLOCKS, SUBTITLE, TITLE

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DOCS = REPO / 'docs'
IMG = DOCS / 'img'

FONT = 'Leelawadee UI'
MONO = 'Consolas'
DARK = RGBColor(0x1B, 0x24, 0x40)
BLUE = RGBColor(0x2B, 0x50, 0xC8)
GREY = RGBColor(0x5A, 0x63, 0x80)

# ---------------------------------------------------------------- Markdown

def build_markdown():
    out = [f'# {TITLE}', '', f'> {SUBTITLE}', '',
           '🎮 **เล่นเลยไม่ต้องติดตั้ง:** [ดาวน์โหลดเกม (Windows .exe / Mac .app)]'
           '(https://github.com/jiraphat-ai/Ram-jump-obby/releases/latest)', '',
           '📄 ฉบับพิมพ์: [PDF](docs/MAC-GUIDE.th.pdf) · [Word](docs/MAC-GUIDE.th.docx)', '']
    for b in BLOCKS:
        kind = b[0]
        if kind == 'h1':
            out += [f'## {b[1]}', '']
        elif kind == 'h2':
            out += [f'### {b[1]}', '']
        elif kind == 'p':
            out += [b[1], '']
        elif kind == 'steps':
            out += [f'{i}. {s}' for i, s in enumerate(b[1], 1)] + ['']
        elif kind == 'bullets':
            out += [f'- {s}' for s in b[1]] + ['']
        elif kind == 'code':
            out += ['```bash', b[1], '```', '']
        elif kind == 'img':
            out += [f'![{b[2]}](docs/img/{b[1]})', f'*{b[2]}*', '']
        elif kind in ('tip', 'warn', 'adult'):
            icon = {'tip': '💡', 'warn': '⚠️', 'adult': '👨‍👩‍👦'}[kind]
            out += [f'> {icon} {b[1]}', '']
        elif kind == 'table':
            head, rows = b[1], b[2]
            out += ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
            out += ['| ' + ' | '.join(c.replace('|', '\\|') for c in r) + ' |' for r in rows] + ['']
    (REPO / 'README.md').write_text('\n'.join(out), encoding='utf-8', newline='\n')

# ---------------------------------------------------------------- Word

def set_font(run, name, size=None, bold=None, color=None):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    for attr in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rfonts.set(qn(attr), name)
    if size:
        run.font.size = Pt(size)
        cs = OxmlElement('w:szCs')
        cs.set(qn('w:val'), str(int(size * 2)))
        rpr.append(cs)
    if bold is not None:
        run.bold = bold
        if bold:
            rpr.append(OxmlElement('w:bCs'))
    if color is not None:
        run.font.color.rgb = color


def shade_par(par, fill, border=None):
    ppr = par._element.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill)
    ppr.append(shd)
    if border:
        bdr = OxmlElement('w:pBdr')
        left = OxmlElement('w:left')
        left.set(qn('w:val'), 'single'); left.set(qn('w:sz'), '24'); left.set(qn('w:space'), '8'); left.set(qn('w:color'), border)
        bdr.append(left)
        ppr.insert(0, bdr)


def shade_cell(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill)
    tcpr.append(shd)


TOKEN = re.compile(r'(\*\*.+?\*\*|`[^`]+`)')


def add_rich(par, text, size=13, color=DARK):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            set_font(par.add_run(part[2:-2]), FONT, size, True, color)
        elif part.startswith('`') and part.endswith('`'):
            set_font(par.add_run(part[1:-1]), MONO, size - 1, False, RGBColor(0xA8, 0x34, 0x1A))
        else:
            set_font(par.add_run(part), FONT, size, False, color)


def spacing(par, before=0, after=6, line=1.25):
    pf = par.paragraph_format
    pf.space_before = Pt(before); pf.space_after = Pt(after); pf.line_spacing = line


def page_number_footer(sec):
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(fp.add_run('Ram’s Jump Obby · คู่มือ Mac · หน้า '), FONT, 9, color=GREY)
    run = fp.add_run()
    for tag, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
        if tag:
            f = OxmlElement('w:fldChar'); f.set(qn('w:fldCharType'), tag); run._element.append(f)
        else:
            it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; run._element.append(it)
    set_font(run, FONT, 9, color=GREY)


def build_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.0)
    usable = Cm(17)
    page_number_footer(sec)

    p = doc.add_paragraph(); spacing(p, 0, 4)
    set_font(p.add_run(TITLE), FONT, 26, True, BLUE)
    p = doc.add_paragraph(); spacing(p, 0, 14)
    set_font(p.add_run(SUBTITLE), FONT, 13, False, RGBColor(0x3D, 0x47, 0x66))

    for b in BLOCKS:
        kind = b[0]
        if kind == 'pagebreak':
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif kind in ('h1', 'h2'):
            p = doc.add_paragraph(style='Heading 1' if kind == 'h1' else 'Heading 2')
            spacing(p, 6 if kind == 'h1' else 10, 8 if kind == 'h1' else 6)
            p.paragraph_format.keep_with_next = True
            set_font(p.add_run(b[1]), FONT, 20 if kind == 'h1' else 15, True, BLUE if kind == 'h1' else DARK)
        elif kind == 'p':
            p = doc.add_paragraph(); spacing(p, 0, 8); add_rich(p, b[1])
        elif kind in ('steps', 'bullets'):
            for i, s in enumerate(b[1], 1):
                p = doc.add_paragraph(); spacing(p, 0, 4)
                p.paragraph_format.left_indent = Cm(1.0)
                p.paragraph_format.first_line_indent = Cm(-0.8)
                p.paragraph_format.tab_stops.add_tab_stop(Cm(1.0))
                set_font(p.add_run((f'{i}.' if kind == 'steps' else '•') + '\t'), FONT, 13, True, BLUE)
                add_rich(p, s)
            doc.paragraphs[-1].paragraph_format.space_after = Pt(10)
        elif kind == 'code':
            lines = b[1].split('\n')
            for j, line in enumerate(lines):
                p = doc.add_paragraph(); spacing(p, 6 if j == 0 else 0, 6 if j == len(lines) - 1 else 0, 1.15)
                p.paragraph_format.left_indent = Cm(0.3)
                p.paragraph_format.keep_with_next = j < len(lines) - 1
                shade_par(p, '16224A')
                set_font(p.add_run(line or ' '), MONO, 11.5, False, RGBColor(0xF4, 0xF1, 0xE8))
        elif kind == 'img':
            p = doc.add_paragraph(); spacing(p, 6, 2)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.add_run().add_picture(str(IMG / b[1]), width=Cm(12) if b[1] == 'game.png' else usable)
            p = doc.add_paragraph(); spacing(p, 0, 12)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(b[2]); set_font(r, FONT, 10.5, False, GREY); r.italic = True
        elif kind in ('tip', 'warn', 'adult'):
            fill, line, icon = {'tip': ('E2F2C8', '3B6A12', '💡 '), 'warn': ('FBD9CF', 'A8341A', '⚠️ '),
                                'adult': ('FFF0B3', '8A5A00', '👨‍👩‍👦 ')}[kind]
            p = doc.add_paragraph(); spacing(p, 4, 10)
            p.paragraph_format.left_indent = Cm(0.4); p.paragraph_format.right_indent = Cm(0.2)
            shade_par(p, fill, line)
            add_rich(p, icon + b[1], 12.5)
        elif kind == 'table':
            head, rows = b[1], b[2]
            t = doc.add_table(rows=1 + len(rows), cols=len(head))
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            t.style = 'Table Grid'
            for c, h in enumerate(head):
                cell = t.rows[0].cells[c]; shade_cell(cell, '2B50C8')
                cp = cell.paragraphs[0]; spacing(cp, 2, 2, 1.1)
                set_font(cp.add_run(h), FONT, 12, True, RGBColor(0xFF, 0xFF, 0xFF))
            for ri, row in enumerate(rows, 1):
                for c, val in enumerate(row):
                    cell = t.rows[ri].cells[c]
                    if ri % 2 == 0:
                        shade_cell(cell, 'EEF2FB')
                    cp = cell.paragraphs[0]; spacing(cp, 2, 2, 1.1)
                    if c == 0 and head[0] in ('คำสั่ง', 'ไฟล์'):
                        set_font(cp.add_run(val), MONO, 11, False, RGBColor(0xA8, 0x34, 0x1A))
                    else:
                        add_rich(cp, val, 12)
            doc.add_paragraph().paragraph_format.space_after = Pt(4)

    out = DOCS / 'MAC-GUIDE.th.docx'
    doc.save(out)
    return out


def to_pdf(docx_path):
    """Microsoft Word (Windows) saves the PDF, so Thai text and pictures look the same as in Word."""
    pdf = docx_path.with_suffix('.pdf')
    ps = (f"$w = New-Object -ComObject Word.Application; $w.Visible = $false; "
          f"$d = $w.Documents.Open('{docx_path}'); $d.SaveAs([ref]'{pdf}', [ref]17); "
          f"$d.Close(); $w.Quit()")
    subprocess.run(['powershell', '-NoProfile', '-Command', ps], check=True)
    return pdf


if __name__ == '__main__':
    build_markdown()
    d = build_docx()
    print('docx', d)
    print('pdf', to_pdf(d))
