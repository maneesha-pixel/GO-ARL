from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document('ref.docx')
S={s.name:s for s in d.styles}
def font(s,size=None,bold=None,italic=None,name="Times New Roman"):
    f=s.font
    rpr=s.element.get_or_add_rPr(); rf=rpr.find(qn('w:rFonts'))
    if rf is None: rf=OxmlElement('w:rFonts'); rpr.insert(0,rf)
    for a in list(rf.attrib): del rf.attrib[a]
    for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),name)
    if size: f.size=Pt(size)
    if bold is not None: f.bold=bold
    if italic is not None: f.italic=italic
    f.color.rgb=RGBColor(0,0,0)
for n in ['Normal','Body Text','First Paragraph']:
    s=S[n]; font(s,11); pf=s.paragraph_format; pf.line_spacing=1.5; pf.space_after=Pt(6); pf.space_before=Pt(0)
    pf.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
c=S['Compact']; font(c,9); c.paragraph_format.line_spacing=1.0; c.paragraph_format.space_after=Pt(1); c.paragraph_format.space_before=Pt(1); c.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.LEFT
for n,sz,it in [('Heading 1',12,False),('Heading 2',11,True),('Heading 3',11,True)]:
    s=S[n]; font(s,sz,bold=True,italic=it)
    s.paragraph_format.space_before=Pt(12); s.paragraph_format.space_after=Pt(6); s.paragraph_format.keep_with_next=True
t=S['Title']; font(t,15,bold=True); t.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER; t.paragraph_format.space_after=Pt(12); t.paragraph_format.line_spacing=1.15
for n in ['Table Caption','Image Caption']:
    s=S[n]; font(s,10,italic=False); s.paragraph_format.line_spacing=1.15; s.paragraph_format.space_after=Pt(8); s.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
S['Table Caption'].paragraph_format.keep_with_next=True; S['Table Caption'].paragraph_format.space_before=Pt(10)
S['Captioned Figure'].paragraph_format.keep_with_next=True
S['Figure'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER; S['Captioned Figure'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER
def pstyle(name,size,align=WD_ALIGN_PARAGRAPH.LEFT,italic=False,ls=1.15,after=4):
    s=S.get(name) or d.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
    s.base_style=S['Normal']; font(s,size,italic=italic)
    s.paragraph_format.alignment=align; s.paragraph_format.line_spacing=ls; s.paragraph_format.space_after=Pt(after); return s
pstyle('Author',12,WD_ALIGN_PARAGRAPH.CENTER,after=8)
pstyle('Affiliation',10,italic=True)
pstyle('TableNote',9,italic=True,after=10)
r=pstyle('Reference',10,ls=1.15,after=3); r.paragraph_format.left_indent=Inches(0.4); r.paragraph_format.first_line_indent=Inches(-0.4)
e=pstyle('Equation',11,ls=1.3,after=6); e.paragraph_format.space_before=Pt(4)
e.paragraph_format.tab_stops.add_tab_stop(Inches(3.25),WD_TAB_ALIGNMENT.CENTER)
e.paragraph_format.tab_stops.add_tab_stop(Inches(6.5),WD_TAB_ALIGNMENT.RIGHT)
v=d.styles.add_style('Verify',WD_STYLE_TYPE.CHARACTER)
rpr=v.element.get_or_add_rPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:val'),'clear'); shd.set(qn('w:color'),'auto'); shd.set(qn('w:fill'),'FFF200'); rpr.append(shd)
for sec in d.sections:
    sec.page_width=Inches(8.5); sec.page_height=Inches(11)
    for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(sec,m,Inches(1))
d.save('ref.docx')
