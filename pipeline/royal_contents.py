from PIL import Image, ImageDraw, ImageFont, ImageChops
import sys
A='/home/claude/habbaa-product-images/drive/b1/ai/'
O='/home/claude/habbaa-product-images/drive/b1/contents/'
F='/home/claude/habbaa-product-images/pipeline/fonts/Tajawal-'
f=lambda w,s:ImageFont.truetype(F+w+'.ttf',s)
GOLD=(156,132,102);DARK=(60,55,50);GREY=(120,115,110)
TIER={'BASIC':('أساسي','Basic',4),'MID':('وسط','Plus',6),'ROYAL':('ملكي','Royal',8)}
def im(k,i):return Image.open(f'{A}HB-ROYAL-{k}_{i}.jpg').convert('RGB')
def sq(img,box):return img.crop(box)
def items(t,c):
    k=f'{t}-{c}'
    L=[('كيس لحاف','1 Duvet Cover','240 x 260 cm',sq(im(k,2),(900,800,1900,1800))),
       ('شرشف بمطاط','1 Fitted Sheet','180 x 200 + 35 cm',sq(im(k,4),(300,700,1500,1900))),
       ('2 كيس مخدة','2 Pillowcases','58 x 86 cm',sq(im(k,3) if c=='STR' else im(k,5),(400,300,1600,1500)))]
    if t in('MID','ROYAL'):
        L+=[('حشوة لحاف','1 Duvet Insert','',sq(im(k,1),(450,1250,1050,1850))),
            ('واقي مرتبة','1 Mattress Protector','180 x 200 cm',sq(im(k,5),(300,500,1700,1900)))]
    if t=='ROYAL':
        L+=[('2 مخدة','2 Pillows','',sq(im(k,1),(200,200,800,800)))]
    return L
def circ(img,d):
    img=img.resize((d,d));m=Image.new('L',(d*4,d*4),0);ImageDraw.Draw(m).ellipse((0,0,d*4-1,d*4-1),fill=255)
    out=Image.new('RGB',(d,d),'white');out.paste(img,(0,0),m.resize((d,d),Image.LANCZOS));return out
def trim(img):
    bg=Image.new('RGB',img.size,(255,255,255));b=ImageChops.difference(img,bg).convert('L').point(lambda p:255 if p>12 else 0).getbbox();return img.crop(b)
def build(t,c):
    ar,en,n=TIER[t];W=2000;C=Image.new('RGB',(W,W),'white');d=ImageDraw.Draw(C)
    col_ar='سادة' if c=='PLN' else 'مقلم';col_en='Plain' if c=='PLN' else 'Striped'
    d.text((W/2,95),f'الطقم الملكي {ar} {n} قطع، أبيض {col_ar}',font=f('Bold',78),fill=DARK,anchor='mm',direction='rtl')
    d.text((W/2,200),f'Royal Bedding Set, {en} Level, {n} Pieces, {col_en} White',font=f('Bold',70),fill=GREY,anchor='mm')
    d.text((W/2-30,285),'King Size 180 x 200 cm  |  100% Cotton',font=f('Medium',46),fill=GOLD,anchor='mm')
    L=items(t,c);rows=(len(L)+2)//3;top=330;tileH=330;bot=W-30-rows*tileH
    p=trim(im(f'{t}-{c}',1));s=min((W-300)/p.width,(bot-top-20)/p.height);p=p.resize((int(p.width*s),int(p.height*s)),Image.LANCZOS)
    C.paste(p,((W-p.width)//2,top+(bot-top-p.height)//2))
    tw=W//3;D=210
    for i,(na,ne,sz,th) in enumerate(L):
        r,k=divmod(i,3);cnt=min(3,len(L)-r*3);x0=(W-cnt*tw)//2+(cnt-1-k)*tw;y0=bot+r*tileH
        cx=x0+tw-30-D;cy=y0+(tileH-D)//2;C.paste(circ(th,D),(cx,cy));d.ellipse((cx-3,cy-3,cx+D+3,cy+D+3),outline=GREY,width=5)
        tx=x0+20+(cx-x0-20)//2;yy=y0+tileH//2
        d.text((tx,yy-85),na,font=f('Bold',50),fill=DARK,anchor='mm',direction='rtl')
        fe=f('Bold',40);w=d.textlength(ne,font=fe)+50;d.rounded_rectangle((tx-w/2,yy-38,tx+w/2,yy+28),radius=33,fill=GOLD)
        d.text((tx,yy-5),ne,font=fe,fill='white',anchor='mm')
        if sz:d.text((tx,yy+70),sz,font=f('Medium',40),fill=DARK,anchor='mm')
    C.save(f'{O}HB-ROYAL-{t}-{c}_contents.jpg',quality=92)
for t in TIER:
    for c in('PLN','STR'):build(t,c)
