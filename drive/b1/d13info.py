import sys,os
sys.path.insert(0,'/home/claude/habbaa-product-images/drive/b1')
os.chdir('/home/claude/habbaa-product-images/drive/b1')
exec(open('info.py').read().split("if __name__ == '__main__':")[0])
exec(open('/home/claude/d13/d13content.py').read().split("BAN = [")[0])
from PIL import Image
import numpy as np
for k,v in D.items():
    P[k]=v; PACK[k]=v['pack']
    en=v['en_title'].split('HABBAA ',1)[1].split(',')[0]
    if len(en)>38: en=' '.join(en.split()[:4])
    SHORT[k]=('',en)
    m=f'{B}/ai/{k}_1.jpg'
    features(k,m,f'{B}/ai/{k}_4.jpg'); pack(k,m,f'{B}/ai/{k}_5.jpg')
    im=Image.open(m).convert('RGB'); a=np.array(im); ys,xs=np.where(a.min(axis=2)<235)
    cx,cy=int(xs.mean()),int(ys.mean()); w=int(max(xs.max()-xs.min(),ys.max()-ys.min())*0.55)
    w=max(w,700); x0=max(0,min(2000-w,cx-w//2)); y0=max(0,min(2000-w,cy-w//2))
    im.crop((x0,y0,x0+w,y0+w)).resize((2000,2000),Image.LANCZOS).save(f'{B}/ai/{k}_6.jpg',quality=92)
print('done')
