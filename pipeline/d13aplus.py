import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HB_FONTS', '/home/claude/habbaa-product-images/pipeline/fonts')
exec(open('aplus_b1.py').read().split("FAM = {")[0])
A='/home/claude/habbaa-product-images/drive/b1/ai/'
g=lambda s,n: f'{A}HB-D13-{s}_{n}.jpg'
def F(sku_hero, hn, hero_ar, sub_ar, uses_title, tiles, feat_sku, feat_title, feats, alt, en, skus, alt_en):
    return dict(hero=(g(sku_hero,hn),hero_ar,sub_ar), uses=(uses_title,[(g(s,n),l) for s,n,l in tiles]), feat=(g(feat_sku,1),feat_title,feats), alt=alt, en=en, panel=True, skus=skus, alt_en=alt_en)
def E(hh,hs,ut,ul,ft,ff): return {"hero":{"head":hh,"sub":hs},"uses":{"title":ut,"labels":ul},"feat":{"type":"list","title":ft,"feats":ff}}
FAM={}

FAM['d13-organize']=F('SPICEBOX3',2,['ترتيب وإضاءة','تركيب سهل'],['منظم توابل وعلاقات لاصقة وإضاءة بحساس','للمطبخ والغرف والممر'],
  'رتب كل ركن',[('SPICEBOX3',2,'المطبخ'),('HOOKS-ANIMAL3',2,'غرفة الأطفال'),('HOOKS-STAR4',2,'المدخل'),('NIGHTLIGHT',2,'الدولاب')],
  'SPICEBOX3','منظم توابل 3 علب',[('3 علب شفافة','في إطار واحد'),('بدون تخريم','شريط لاصق قوي'),('يوفر المساحة','تحت الخزانة أو على الحائط'),('محتوى ظاهر','التوابل والسكر والشاي')],
  ['منظم توابل HABBAA تحت خزانة المطبخ','استخدامات منتجات HABBAA لترتيب البيت','مميزات منظم توابل HABBAA 3 علب'],
  E(["Organize and Light","Easy to Install"],["Spice organizer, adhesive hooks and a motion light","for the kitchen, rooms and hallway"],"Organize Every Corner",["Kitchen","Kids Room","Entryway","Closet"],"3 Box Spice Organizer",[["3 Clear Boxes","In one frame"],["No Drilling","Strong adhesive tape"],["Saves Space","Under a cabinet or on a wall"],["See Inside","Spices, sugar and tea"]]),
  ['SPICEBOX3','HOOKS-ANIMAL3','HOOKS-STAR4','NIGHTLIGHT'],
  ['HABBAA spice organizer under a kitchen cabinet','HABBAA home organizing products in use','HABBAA 3 box spice organizer features'])

FAM['d13-tools']=F('DUSTER',2,['أدوات يومية','للبيت والمطبخ'],['منفضة غبار وفرشاة خشب ومقص مطبخ وحكاكة ظهر','عملية وسهلة الاستعمال'],
  'لكل مهمة أداة',[('DUSTER',2,'الصالة'),('BRUSH-WOOD',2,'المغسلة'),('SCISSORS',2,'المطبخ'),('BACKSCRATCHER',2,'الكنبة')],
  'SCISSORS','مقص مطبخ متعدد',[('ستانلس ستيل','للاستعمال اليومي'),('مقبض مريح','برتقالي ورمادي'),('فتاحة زجاجات','في المقبض'),('للمطبخ','الأعشاب والخضار والأكياس')],
  ['منفضة غبار HABBAA على رف التلفزيون','استخدامات أدوات HABBAA اليومية في البيت','مميزات مقص المطبخ HABBAA'],
  E(["Everyday Tools","for Home and Kitchen"],["Duster, wooden brush, kitchen scissors and back scratcher","practical and easy to use"],"A Tool for Every Job",["Living Room","Sink","Kitchen","Sofa"],"Multi Use Kitchen Scissors",[["Stainless Steel","For daily use"],["Comfort Grip","Orange and grey"],["Bottle Opener","In the handle"],["For the Kitchen","Herbs, vegetables and bags"]]),
  ['DUSTER','BRUSH-WOOD','SCISSORS','BACKSCRATCHER'],
  ['HABBAA duster on a TV shelf','HABBAA everyday home tools in use','HABBAA kitchen scissors features'])

FAM['d13-personal']=F('SHOWERCAP',2,['أغراضك الشخصية','كل يوم'],['أمشاط وربطات وطواقي وشبشب للبيت','للبيت والسفر'],
  'روتينك اليومي',[('COMB-WOOD',2,'تسريح الشعر'),('HAIRTIE',2,'ربط الشعر'),('SHOWERCAP',3,'الاستحمام'),('SLIPPERS-EMOJI',2,'غرفة النوم')],
  'SHOWERCAP','طواقي استحمام',[('خفيفة جداً','سهلة الحمل'),('حافة مطاطية','تثبت على الرأس'),('ألوان','وردي وبنفسجي وأزرق'),('للبيت والسفر','خفيفة وتنطوي')],
  ['طاقية استحمام HABBAA في الحمام','استخدامات منتجات HABBAA الشخصية','مميزات طواقي استحمام HABBAA'],
  E(["Your Personal Items","Every Day"],["Combs, hair ties, caps and house slippers","for home and travel"],"Your Daily Routine",["Combing","Hair Ties","Shower","Bedroom"],"Shower Caps",[["Very Light","Easy to carry"],["Elastic Edge","Stays on the head"],["Colours","Pink, purple and blue"],["Home and Travel","Light and foldable"]]),
  ['COMB-WOOD','CUTICLE','FLOSS6','HAIRNET','SHOWERCAP','HAIRTIE','SLIPPERS-EMOJI'],
  ['HABBAA shower cap hanging in a bathroom','HABBAA personal items in use','HABBAA shower caps features'])

FAM['d13-party']=F('PARTYHAT',2,['زينة الحفلات','لامعة وملونة'],['قبعات وزينة لامعة وأعواد كيك وظروف','لأعياد الميلاد والنجاح'],
  'جهز حفلتك',[('PARTYHAT',3,'القبعات'),('GARLAND-BLU',2,'الجدار'),('CAKEPICKS',2,'الكيك'),('ENVELOPES',2,'الدعوات')],
  'PARTYHAT','قبعات حفلات',[('قبعات ملونة','ألوان لامعة مختلفة'),('ورق هولوغرام','بنقوش لامعة'),('حافة شراشيب','ملونة'),('تنبيه','ليست لأقل من 3 سنوات')],
  ['قبعات حفلات HABBAA على طاولة عيد ميلاد','استخدامات زينة حفلات HABBAA','مميزات قبعات حفلات HABBAA'],
  E(["Party Decorations","Shiny and Colourful"],["Hats, tinsel, cake picks and envelopes","for birthdays and graduations"],"Get Your Party Ready",["Hats","Wall","Cake","Invitations"],"Party Hats",[["Colourful Hats","Different shiny colours"],["Holographic Paper","Shiny patterns"],["Tinsel Trim","Colourful"],["Caution","Not for under 3 years"]]),
  ['PARTYHAT','GARLAND-BLU','GARLAND-GRN','GARLAND-HEART','CAKEPICKS','ENVELOPES'],
  ['HABBAA party hats on a birthday table','HABBAA party decorations in use','HABBAA party hats features'])

FAM['d13-ramadan']=F('LIGHTS-LANTERN',2,['زينة رمضان','فوانيس مضيئة'],['فانوس LED وإضاءة فوانيس ذهبية','تعمل بالبطارية'],
  'نور بيتك في رمضان',[('LIGHTS-LANTERN',2,'النافذة'),('LIGHTS-LANTERN',3,'المجلس'),('LANTERN-LED',2,'السفرة'),('LANTERN-LED',3,'الطاولة')],
  'LANTERN-LED','فانوس LED ذهبي',[('شكل فانوس','ذهبي قديم'),('ضوء LED','3 بطاريات AAA'),('سلسلة','للتعليق أو الوقوف'),('خفيف','بلاستيك')],
  ['إضاءة فوانيس HABBAA الذهبية على نافذة','استخدامات زينة رمضان من HABBAA','مميزات فانوس HABBAA LED'],
  E(["Ramadan Decor","Glowing Lanterns"],["LED lantern and gold lantern string lights","battery operated"],"Light Up Your Ramadan",["Window","Majlis","Dining","Table"],"Gold LED Lantern",[["Lantern Shape","Classic gold"],["LED Light","3 AAA batteries"],["Chain","Hang it or stand it"],["Light","Plastic body"]]),
  ['LANTERN-LED','LIGHTS-LANTERN'],
  ['HABBAA gold lantern lights on a window','HABBAA Ramadan decor in use','HABBAA LED lantern features'])

FAM['d13-school']=F('ERASER4',2,['أدوات المدرسة','والأعمال اليدوية'],['ممحايات ملونة وإبر كروشيه وأصابع شمع','للمدرسة والهوايات'],
  'ذاكر واصنع',[('ERASER4',2,'المدرسة'),('ERASER4',3,'الرسم'),('CROCHET4',2,'الكروشيه'),('GLUESTICK',2,'اللصق')],
  'ERASER4','ممحايات بتلات',[('4 ممحايات','4 ألوان'),('شكل بتلات','تتجمع وردة'),('للقلم الرصاص','تمسح بسهولة'),('فكرة هدية','للمقلمة')],
  ['ممحايات HABBAA الملونة على مكتب المدرسة','استخدامات أدوات HABBAA للمدرسة والهوايات','مميزات ممحايات HABBAA'],
  E(["School Supplies","and Crafts"],["Colourful erasers, crochet hooks and glue sticks","for school and hobbies"],"Study and Create",["School","Drawing","Crochet","Gluing"],"Petal Erasers",[["4 Erasers","4 colours"],["Petal Shape","Forms a flower"],["For Pencil","Erases easily"],["Gift Idea","For the pencil case"]]),
  ['ERASER4','CROCHET4','GLUESTICK'],
  ['HABBAA colourful erasers on a school desk','HABBAA school and craft supplies in use','HABBAA erasers features'])

FAM['d13-gifts']=F('MUGBOX-NIQAB',2,['هدايا جاهزة','وتوزيعات'],['كوب سيراميك بعلبة هدية وميداليات مفاتيح','للأصدقاء والمناسبات'],
  'هدية لكل مناسبة',[('MUGBOX-NIQAB',2,'الإهداء'),('MUGBOX-NIQAB',3,'الضيافة'),('KEYCHAIN12',2,'المفاتيح'),('KEYCHAIN12',3,'الشنطة')],
  'MUGBOX-NIQAB','كوب في علبة هدية',[('كوب سيراميك','رسمة فتاة بالنقاب'),('علبة شفافة','بخيط جوت'),('جاهز للإهداء','بدون تغليف'),('للمشروبات','القهوة والشاي')],
  ['كوب هدية HABBAA في علبة شفافة','استخدامات هدايا HABBAA','مميزات كوب HABBAA في علبة هدية'],
  E(["Ready Gifts","and Giveaways"],["Ceramic mug in a gift box and keychains","for friends and occasions"],"A Gift for Every Occasion",["Gifting","Hosting","Keys","Bag"],"Mug in a Gift Box",[["Ceramic Mug","Niqab girl illustration"],["Clear Box","With jute twine"],["Ready to Gift","No wrapping needed"],["For Drinks","Coffee and tea"]]),
  ['MUGBOX-NIQAB','KEYCHAIN12'],
  ['HABBAA gift mug in a clear box','HABBAA gifts in use','HABBAA gift box mug features'])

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
BLOCK_EN=['knife','blade']
def texts(c):
    t=c['hero'][1]+c['hero'][2]+[c['uses'][0]]+[l for _,l in c['uses'][1]]+[c['feat'][1]]
    for x,y in c['feat'][2]: t+=[x,y]
    return t+c['alt']
bad=[(k,b,t) for k,c in FAM.items() for t in texts(c) for b in BLOCK if b in re.sub(r'[\sً-ْـ]','',t)]
for k,c in FAM.items():
    j=' '.join(c['hero'][1]+c['hero'][2]+[c['uses'][0]]+[l for _,l in c['uses'][1]]); s=re.sub(r'[\sً-ْ]','',j)
    bad+=[(k,b,'joined') for b in BLOCK if b in s]
    e=json.dumps(c['en']).lower()+' '.join(c['alt_en']).lower(); bad+=[(k,b,'en') for b in BLOCK_EN if b in e]
if bad: print('BLOCKED',bad); sys.exit(1)
if __name__=="__main__" and "--check" not in sys.argv:
    os.makedirs('/home/claude/habbaa-product-images/pipeline/pro/en_copy/v2',exist_ok=True)
    for k in sys.argv[1:] or list(FAM):
        c=FAM[k]
        L.hero(widesrc(c['hero'][0],k),c['hero'][1],c['hero'][2],O+f'{k}-1-hero',panel=c['panel'])
        L.uses(c['uses'][1],c['uses'][0],O+f'{k}-2-uses')
        L.features(c['feat'][0],c['feat'][1],c['feat'][2],O+f'{k}-3-feat',photo='pad')
        json.dump(c['en'],open(f'/home/claude/habbaa-product-images/pipeline/pro/en_copy/v2/{k}.json','w'),ensure_ascii=False)
        print('done',k)
