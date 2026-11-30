"""Make a 1200x630 share card for a post: python3 _tools/make_card.py "Post title" images/cards/<slug>.jpg [--fonts assets/fonts/]"""
import sys
from PIL import Image, ImageDraw, ImageFont
args=sys.argv[1:]
fonts='assets/fonts/'
if '--fonts' in args:
    i=args.index('--fonts'); fonts=args[i+1]; del args[i:i+2]
title, out = args[0], args[1]
footer_name = title != 'Hadi Hariri'
title=title.replace("'", "’")
W,H=1200,630; BG='#FAF7F2'; INK='#1D1B18'; RED='#A8432A'; MUTED='#8A8378'; RULE='#E2DBCF'
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
M=96
def wrap(font,text,maxw):
    lines=[]; cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textlength(t+'.',font=font)<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
size=96
while True:
    f=ImageFont.truetype(fonts+'newsreader.woff',size)
    lines=wrap(f,title,W-2*M); lh=int(size*1.12)
    if len(lines)*lh<=H-2*M-90 or size<=56: break
    size-=4
y=M-10
for i,l in enumerate(lines):
    d.text((M,y),l,font=f,fill=INK)
    if i==len(lines)-1:
        x=M+d.textlength(l,font=f); r=f.size*0.09; base=y+f.getbbox('h')[3]
        d.ellipse((x+r*0.6,base-2*r,x+r*2.6,base),fill=RED)
    y+=lh
d.line((M,H-M-40,W-M,H-M-40),fill=RULE,width=2)
s=ImageFont.truetype(fonts+'source-sans-3.woff',30)
if footer_name: d.text((M,H-M-16),'Hadi Hariri',font=s,fill=INK)
tw=d.textlength('hadihariri.com',font=s)
d.text((W-M-tw,H-M-16),'hadihariri.com',font=s,fill=MUTED)
im.save(out,quality=90,optimize=True,progressive=True)
