"""Typeset the four local Chinese HTML sections into a PDF without network access."""
import html, io, os, re
from pathlib import Path
import fitz
from fontTools import subset
from fontTools.ttLib import TTFont
root=Path(__file__).resolve().parent
raw=(root/'research-report-zh.html').read_text(encoding='utf-8')
def clean(s):
    return html.unescape(re.sub('<[^>]+>','',s)).strip()
def font(weight):
    folder=Path(os.environ.get('NOTO_DIR','/usr/share/fonts/opentype/noto'))
    f=TTFont(folder/f'NotoSansCJK-{weight}.ttc',fontNumber=2)
    sub=subset.Subsetter(options=subset.Options(retain_gids=True))
    sub.populate(text=clean(raw))
    sub.subset(f)
    buf=io.BytesIO()
    f.save(buf)
    return fitz.Font(fontbuffer=buf.getvalue())
fns=[font('Regular'),font('Bold')]
w,h=595,842
mar=49; iw=w-2*mar
ink=(.085,.175,.24);teal=(.04,.39,.43);orange=(.63,.24,.1)
pale=(.92,.96,.955);edge=(.68,.79,.8)
doc=fitz.open()
def tl(s,size,b=0):
    return fns[b].text_length(s,fontsize=size)
def txt(x,y,s,size=10,b=0,c=ink):
    if draw:
        pg.insert_text((x,y),s,fontsize=size,fontname='NO'+str(b),color=c)
def line(y,x=mar,x1=w-mar):
    if draw:pg.draw_line((x,y),(x1,y),color=edge,width=.65)
def bg(y,ht,accent=False):
    if draw:
        pg.draw_rect((mar,y,w-mar,y+ht),width=0,fill=pale,color=None)
        if accent:pg.draw_line((mar,y),(mar,y+ht),color=teal,width=2)
def wrap(s,size,b,width):
    row='';rows=[]
    for t in re.findall(r'[A-Za-z0-9._/]+|.',s):
        if row and tl(row+t,size,b)>width and t not in '。？，、：；）】。':
            rows.append(row.rstrip());row=''
        if row or t!=' ':row+=t
    if row:rows.append(row)
    return rows
def layout(sec,scale):
    y=65
    for item in sec.splitlines():
        a=item.strip();s=clean(a)
        if a.startswith(('<header','<footer')):
            footer=a.startswith('<footer')
            left,right=re.findall('<span>(.*?)</span>',a)
            yy=814 if footer else 37
            txt(mar,yy,left,8.5,1,teal);txt(w-mar-tl(right,8.5,1),yy,right,8.5,1,teal)
            line(799 if footer else 46)
        elif a.startswith('<h'):
            major=a.startswith(('<h1','<h2'))
            size=(20 if major else 12.2)*scale
            y+=size*.9 if major else size*1.12
            txt(mar,y,s,size,1,ink if major else teal);y+=size*.66
        elif a.startswith('<figure'):
            name=re.search(r'src="(.*?)"',a).group(1)
            with fitz.open((root/name).with_suffix('.pdf')) as d:
                rect=d[0].rect
                hh=iw*rect.height/rect.width
                if draw:pg.show_pdf_page(fitz.Rect(mar,y+3,w-mar,y+3+hh),d,0)
            y+=hh+9
            for row in wrap(s,8.6,0,iw-6):
                y+=12.3;txt(mar+2,y,row,8.6,0,teal)
            y+=6
        elif a.startswith(('<tr','<table')):
            heads='<th' in a
            cells=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',a)
            cw=[.5,.25,.25] if len(cells)==3 else [.225,.775]
            size=9.55*scale
            rows=[wrap(clean(cell),size,int(heads),ww*iw-16) for ww,cell in zip(cw,cells)]
            ht=max(map(len,rows))*size*1.48+9
            if heads:y+=3;bg(y,ht)
            x=mar
            for ww,cell in zip(cw,rows):
                for j,row in enumerate(cell):
                    txt(x+6,y+size+4+j*size*1.48,row,size,int(heads),teal if heads else ink)
                x+=ww*iw
            y+=ht;line(y)
            if '</table>' in a:y+=7
        elif a.startswith(('<div','<p')):
            box='box' in a; form='formula' in a
            size=(11.2 if (form or 'intro' in a) else 9 if 'small' in a else 10.3)*scale
            pad=10 if box else 0
            rows=wrap(s,size,0,iw-2*pad-5)
            lh=1.62*size
            if box:
                y+=3;bg(y,len(rows)*lh+pad*1.5,True);y+=pad*.7
            for row in rows:
                txt((w-tl(row,size))/2 if form else mar+pad,y+size,row,size,0,orange if box else ink)
                y+=lh
            y+=pad*.8+6*scale
    return y
for sec in re.findall(r'<section>(.*?)</section>',raw,re.S):
    pg=doc.new_page(width=w,height=h)
    for i,f in enumerate(fns):pg.insert_font(fontname='NO'+str(i),fontbuffer=f.buffer)
    draw=False;scale=1.21
    while layout(sec,scale)>785:scale-=.01
    draw=True
    print('Page',len(doc),'scale',round(scale,2),'bottom',round(layout(sec,scale)))
assert len(doc)==4
doc.set_metadata({'title':'佩奇曲线之外的张量价格｜中文研究报告'})
doc.save(root/'research-report-zh.pdf',garbage=4,deflate=True)
