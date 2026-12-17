import re, copy
from docx import Document
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH
d=Document('out_raw.docx')
body=d.element.body
# equation tabs: replace ⇥ in text runs with <w:tab/>
for t in body.iter(qn('w:t')):
    if t.text and '⇥' in t.text:
        r=t.getparent(); parts=t.text.split('⇥'); idx=list(r).index(t); r.remove(t)
        for i,p in enumerate(parts):
            if i>0: r.insert(idx,OxmlElement('w:tab')); idx+=1
            if p:
                nt=OxmlElement('w:t'); nt.text=p; nt.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); r.insert(idx,nt); idx+=1
# tables: booktabs rules, full width, header bold, repeat header
def border(tag,sz):
    b=OxmlElement(tag); b.set(qn('w:val'),'single'); b.set(qn('w:sz'),str(sz)); b.set(qn('w:space'),'0'); b.set(qn('w:color'),'000000'); return b
for tbl in d.tables:
    tp=tbl._tbl.tblPr
    for old in tp.findall(qn('w:tblBorders'))+tp.findall(qn('w:tblW')): tp.remove(old)
    w=OxmlElement('w:tblW'); w.set(qn('w:w'),'5000'); w.set(qn('w:type'),'pct'); tp.append(w)
    bs=OxmlElement('w:tblBorders'); bs.append(border('w:top',8)); bs.append(border('w:bottom',8)); tp.append(bs)
    hdr=tbl.rows[0]
    trpr=hdr._tr.get_or_add_trPr(); th=OxmlElement('w:tblHeader'); trpr.append(th)
    for cell in hdr.cells:
        tcpr=cell._tc.get_or_add_tcPr(); tb=OxmlElement('w:tcBorders'); tb.append(border('w:bottom',6)); tcpr.append(tb)
        for p in cell.paragraphs:
            for r in p.runs: r.bold=True
    for row in tbl.rows:
        trpr=row._tr.get_or_add_trPr(); cs=OxmlElement('w:cantSplit'); trpr.insert(0,cs)

import math
for tbl in d.tables:
    ncol=len(tbl.columns)
    mins=[];extra=[]
    for j in range(ncol):
        texts=[row.cells[j].text for row in tbl.rows]
        lw=max((len(w) for t in texts for w in re.split(r'[ \n]+', t) if w), default=4)
        avg=sum(len(t) for t in texts)/len(texts)
        mins.append((lw+2.2)*100); extra.append(max(avg,lw) if avg>lw+3 else lw*0.3)
    if sum(mins)>=9360:
        widths=[int(m*9360/sum(mins)) for m in mins]
    else:
        rem=9360-sum(mins); te=sum(extra) or 1
        widths=[int(m+rem*e/te) for m,e in zip(mins,extra)]
    grid=tbl._tbl.tblGrid
    for gc,wd in zip(grid.findall(qn('w:gridCol')),widths): gc.set(qn('w:w'),str(wd))
    for row in tbl.rows:
        for j,cell in enumerate(row.cells):
            tcpr=cell._tc.get_or_add_tcPr()
            for o in tcpr.findall(qn('w:tcW')): tcpr.remove(o)
            tw=OxmlElement('w:tcW'); tw.set(qn('w:w'),str(widths[j])); tw.set(qn('w:type'),'dxa'); tcpr.insert(0,tw)
    tp=tbl._tbl.tblPr
    for o in tp.findall(qn('w:tblW'))+tp.findall(qn('w:tblLayout')): tp.remove(o)
    w=OxmlElement('w:tblW'); w.set(qn('w:w'),'9360'); w.set(qn('w:type'),'dxa'); tp.append(w)
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tp.append(lay)
# body list paragraphs: use body size
for para in d.paragraphs:
    if para.style.name=='Compact':
        para.paragraph_format.line_spacing=1.5; para.paragraph_format.space_after=Pt(3)
        for r in para.runs: r.font.size=Pt(11)

# line numbering + page numbers
sec=d.sections[0]; sp=sec._sectPr
ln=OxmlElement('w:lnNumType'); ln.set(qn('w:countBy'),'1'); ln.set(qn('w:restart'),'continuous'); ln.set(qn('w:distance'),'283')
pg=sp.find(qn('w:pgMar'))
for a,v in (('w:header','708'),('w:footer','708'),('w:gutter','0')):
    if pg.get(qn(a)) is None: pg.set(qn(a),v)
pg.addnext(ln)
f=sec.footer; p=f.paragraphs[0] if f.paragraphs else f.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=p.add_run(); 
for typ,txt in [('begin',None),(None,'PAGE'),('end',None)]:
    if typ:
        fc=OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'),typ); r._r.append(fc)
    else:
        it=OxmlElement('w:instrText'); it.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); it.text=txt; r._r.append(it)
r.font.size=Pt(10); r.font.name='Times New Roman'
# page break before Highlights, Abstract? keep: break before Highlights and before "1. Introduction"
from docx.enum.text import WD_BREAK
for para in d.paragraphs:
    if para.style.name.startswith('Heading 1') and para.text.strip() in ('Highlights','1. Introduction'):
        para.paragraph_format.page_break_before=True
# suppress line numbers on title/reference? keep all
d.core_properties.title='GO-ARL: Graph-Informed Goal-Oriented Adaptive Reinforcement Learning'
d.core_properties.author='G. M. Elgirige; H. M. M. Caldera'
d.save('GO-ARL_Manuscript_KBS.docx')
