import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HB_FONTS', '/home/claude/habbaa-product-images/pipeline/fonts')
exec(open('aplus_b1.py').read().split("FAM = {")[0])
A='/home/claude/habbaa-product-images/drive/b1/ai/'
g=lambda s,n: f'{A}HB-D12-{s}_{n}.jpg'
def F(sku_hero, hero_ar, sub_ar, uses_title, tiles, feat_sku, feat_title, feats, alt, en):
    return dict(hero=(g(sku_hero,2),hero_ar,sub_ar), uses=(uses_title,[(g(s,n),l) for s,n,l in tiles]), feat=(g(feat_sku,1),feat_title,feats), alt=alt, en=en, panel=True)
FAM={}

def E(hh,hs,ut,ul,ft,ff): return {"hero":{"head":hh,"sub":hs},"uses":{"title":ut,"labels":ul},"feat":{"type":"list","title":ft,"feats":ff}}
FAM['d12c-spiral']=F('CANDLE-SPIRAL6-BLU',['شموع حلزونية','بألوان معدنية'],['أزرق ووردي وبنفسجي وأحمر','6 شموع في كل عبوة'],
  'اختر لون الحفلة',[('CANDLE-SPIRAL6-BLU',2,'أزرق'),('CANDLE-SPIRAL6-PNK',2,'وردي'),('CANDLE-SPIRAL6-MAG',2,'بنفسجي'),('CANDLE-SPIRAL6-RED',2,'أحمر')],
  'CANDLE-SPIRAL6-RED','شموع حلزونية',[('6 شموع','في كل عبوة'),('4 ألوان','معدنية لامعة'),('عود تثبيت','في الكيك'),('تنبيه','لا تترك مشتعلة')],
  ['شموع حلزونية HABBAA بألوان معدنية','ألوان شموع HABBAA الحلزونية','مميزات شموع HABBAA الحلزونية'],
  E(["Spiral Candles","Metallic Colours"],["Blue, pink, magenta and red","6 candles in every pack"],"Pick Your Party Colour",["Blue","Pink","Magenta","Red"],"Spiral Candles",[["6 Candles","In every pack"],["4 Colours","Shiny metallic"],["Cake Holder","Holds in the cake"],["Caution","Never leave unattended"]]))
FAM['d12c-kitchen']=F('PLATES-FLW',['مطبخ وسفرة','أدوات عملية'],['أطباق شكل وردة وطقم تقشير وأسياخ بامبو','للطبخ والضيافة'],
  'من التحضير للتقديم',[('PARINGSET3-GRN',2,'التحضير'),('SKEWER-BAMBOO',2,'الشوي'),('PLATES-FLW',2,'السفرة'),('PLATES-FLW',3,'الحفلات')],
  'PARINGSET3-GRN','طقم تقشير 3 قطع',[('مقشرة Y','تقشير سريع'),('أداة فواكه','تنطوي للحفظ'),('مقص مطبخ','للأعشاب والأكياس'),('لون أخضر','طقم مرتب')],
  ['أدوات مطبخ وسفرة HABBAA','استخدامات أدوات المطبخ من HABBAA','مميزات طقم تقشير HABBAA 3 قطع'],
  E(["Kitchen and Table","Practical Tools"],["Flower plates, a prep set and bamboo skewers","for cooking and hosting"],"From Prep to Serving",["Prep","Grilling","Table","Parties"],"3 Piece Prep Set",[["Y Peeler","Fast peeling"],["Fruit Tool","Folds for storage"],["Kitchen Scissors","Herbs and bags"],["Green","Matching set"]]))
FAM['d12c-ihram']=F('IHRAM',['إحرام الحج والعمرة','قطعتين'],['إزار ورداء من قماش منشفة ناعم','جاهز للسفر والميقات'],
  'رفيق رحلتك',[('IHRAM',2,'في الشنطة'),('IHRAM',3,'قبل السفر'),('IHRAM',4,'أغراض الرحلة'),('IHRAM',5,'سهل الحمل')],
  'IHRAM','إحرام HABBAA',[('قطعتين','إزار ورداء'),('قماش منشفة','يمتص العرق'),('أبيض','نظيف ومرتب'),('يطوى بسهولة','في أي شنطة')],
  ['إحرام HABBAA للحج والعمرة','استخدامات إحرام HABBAA في السفر','مميزات إحرام HABBAA قطعتين'],
  E(["Hajj and Umrah Ihram","2 Pieces"],["Izar and rida in soft towel fabric","ready for travel and the miqat"],"Your Travel Companion",["In the Suitcase","Before Travel","Trip Essentials","Easy to Carry"],"HABBAA Ihram",[["2 Pieces","Izar and rida"],["Towel Fabric","Absorbs sweat"],["White","Clean and neat"],["Folds Easily","Into any bag"]]))
from PIL import Image, ImageFilter, ImageDraw
def widesrc(p, k):
    im = Image.open(p).convert('RGB'); W, H = 1464, 600
    bg = im.resize((W, int(im.height * W / im.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
    sq = im.resize((H, H), Image.LANCZOS)
    m = Image.new('L', (H, H), 255); d = ImageDraw.Draw(m)
    for i in range(60): d.line([(H - 60 + i, 0), (H - 60 + i, H)], fill=int(255 * (1 - i / 60)))
    bg.paste(sq, (40, 0), m)
    out = f'/tmp/wide_{k}.jpg'; bg.save(out, quality=95); return out

BLOCK=['جماع','مص','كس','لعن','بز','ثدي','علق','هور','جن','نيك','لسبو','فوهة','حاض','شفرة','سكين','سكاك','نصل']
def texts(c):
    t=c['hero'][1]+c['hero'][2]+[c['uses'][0]]+[l for _,l in c['uses'][1]]+[c['feat'][1]]
    for x,y in c['feat'][2]: t+=[x,y]
    return t+c['alt']
bad=[(k,b,t) for k,c in FAM.items() for t in texts(c) for b in BLOCK if b in re.sub(r'[\sً-ْ]','',t)]
bad+=[(k,b) for k,c in FAM.items() for b in BLOCK if b in re.sub(r'[\sً-ْ]','',' '.join(c['hero'][1]+c['hero'][2]))]
if bad: print('BLOCKED',bad); sys.exit(1)
if __name__=="__main__" and "--check" not in sys.argv:
    for k in sys.argv[1:] or list(FAM):
        c=FAM[k]
        L.hero(widesrc(c['hero'][0],k),c['hero'][1],c['hero'][2],O+f'{k}-1-hero',panel=c['panel'])
        L.uses(c['uses'][1],c['uses'][0],O+f'{k}-2-uses')
        L.features(c['feat'][0],c['feat'][1],c['feat'][2],O+f'{k}-3-feat',photo='pad')
        json.dump(c['en'],open(f'/home/claude/habbaa-product-images/pipeline/pro/en_copy/v2/{k}.json','w'),ensure_ascii=False)
        print('done',k)
