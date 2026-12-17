import os,sys,json
os.environ.setdefault('HB_FONTS','/home/claude/habbaa-product-images/pipeline/fonts')
sys.path.insert(0,'.')
import aplus_lib as L
from PIL import Image, ImageDraw, ImageFont
exec(open('d14aplus.py').read().split("if __name__")[0])
def F(w,s): return ImageFont.truetype(os.path.join(os.environ['HB_FONTS'],f'Tajawal-{w}.ttf'),s)
def fitL(d,t,w,s,mx):
    while s>14:
        f=F(w,s)
        if d.textlength(t,font=f)<=mx: return f
        s-=1
    return F(w,s)
def lt(d,x,y,t,f,c):
    b=d.textbbox((0,0),t,font=f); d.text((x-b[0],y-b[1]),t,font=f,fill=c)
def en_hero(k):
    c=FAM[k]; e=c['en']['hero']; src=wide(c['hero'][0],c['hero'][1],k+'en')
    im=Image.open(src).convert('RGB'); DW,DH=1464,600
    h=L.cover(im,DW,DH)
    g=Image.new('L',(DW,DH),0); gd=ImageDraw.Draw(g); x0=DW-820
    for x in range(x0,DW): gd.line([(x,0),(x,DH)],fill=int(min(1,(x-x0)/220)*235))
    h.paste(Image.new('RGB',(DW,DH),(248,246,242)),(0,0),g)
    d=ImageDraw.Draw(h); xl=DW-90-620; mx=620
    lt(d,xl,120,'HABBAA',F('ExtraBold',30),L.ACC); y=175
    for line in e['head']:
        lt(d,xl,y,line,fitL(d,line,'ExtraBold',64,mx),L.INK); y+=88
    y+=25
    for line in e['sub']:
        lt(d,xl,y,line,fitL(d,line,'Medium',32,mx),L.SUB); y+=48
    d.rectangle((xl,y+30,xl+90,y+36),fill=L.ACC)
    h.save(O+f'{k}EN-1-hero-desktop.jpg',quality=92)
    MW,MH=600,450; m=Image.new('RGB',(MW,MH),L.BG); orig=Image.open(S+c['hero'][0]+'.png').convert('RGB')
    orig=ImageOps.mirror(orig) if c['hero'][1] else orig
    m.paste(L.cover(orig,MW,290,0.5),(0,0))
    d=ImageDraw.Draw(m); t=' '.join(e['head']); lt(d,32,308,t,fitL(d,t,'ExtraBold',40,MW-64),L.INK)
    s=' '.join(e['sub']); fs=F('Medium',22); lines=[];cur=''
    for w in s.split():
        tt=(cur+' '+w).strip()
        if d.textlength(tt,font=fs)>MW-64 and cur: lines.append(cur);cur=w
        else: cur=tt
    lines.append(cur); y=368
    for l in lines[:2]: lt(d,32,y,l,fs,L.SUB); y+=34
    m.save(O+f'{k}EN-1-hero-mobile.jpg',quality=92)
import shutil
for k in FAM:
    en_hero(k)
    c=FAM[k]; orig=Image.open(S+c['hero'][0]+'.png').convert('RGB')
    if c['hero'][1]: orig=ImageOps.mirror(orig)
    orig.save('/tmp/orig_'+k+'.jpg',quality=95)
    L.hero('/tmp/orig_'+k+'.jpg',c['head'],c['sub'],'/tmp/arm_'+k,panel=True)
    shutil.copy('/tmp/arm_'+k+'-mobile.jpg',O+k+'-1-hero-mobile.jpg'); print('ok',k)
