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
FAM['d12b-knives']=F('KITSET6-GRN',['أدوات تقطيع','بألوان جديدة'],['أطقم مائدة ولوح تقطيع وطقم ميني','للمطبخ اليومي والرحلات'],
  'اختر ما يناسبك',[('TABLEKNIFE12-GRY',2,'على السفرة'),('TABLEKNIFE12-GRN',2,'تقطيع الفواكه'),('MINIBOARD3-GRN',2,'طقم ميني'),('KITSET6-GRN',3,'طقم مع لوح')],
  'KITSET6-GRN','طقم مطبخ 6 قطع',[('لوح تقطيع','بإطار أخضر'),('أدوات أساسية','للتقطيع اليومي'),('مقص وفتاحة','للمطبخ'),('هدية عملية','لبيت جديد')],
  ['أدوات تقطيع HABBAA بألوان جديدة','استخدامات أدوات التقطيع من HABBAA','مميزات طقم مطبخ HABBAA 6 قطع'],
  E(["Cutting Tools","New Colours"],["Table sets, a board set and a mini set","for daily cooking and trips"],"Pick What Suits You",["On the Table","Fruit Prep","Mini Set","Set with Board"],"6 Piece Kitchen Set",[["Cutting Board","Green rim"],["Essential Tools","For daily prep"],["Scissors and Opener","For the kitchen"],["Practical Gift","For a new home"]]))
FAM['d12b-peelers']=F('PEELKNIFE2-JUL',['مقشرات ومضرب','تحضير أسرع'],['ستانلس ستيل وبلاستيك ملون','للخضار والفواكه والحلا'],
  'تحضير سهل',[('CRINKLE2-BLU',2,'بطاطس مموجة'),('PEELKNIFE2-JUL',2,'شرائح رفيعة'),('PEELKNIFE2-SWV',2,'تقشير سريع'),('WHISK',2,'خفق البيض')],
  'PEELKNIFE2-JUL','مقشرة جوليان',[('ستانلس ستيل','بالكامل'),('أسنان جوليان','شرائح رفيعة'),('مقبض معدني','محزز ومريح'),('سهلة التنظيف','تغسل وتنشف')],
  ['مقشرات ومضرب HABBAA','استخدامات أدوات التحضير من HABBAA','مميزات مقشرة HABBAA جوليان'],
  E(["Peelers and Whisk","Faster Prep"],["Stainless steel and colourful plastic","for vegetables, fruit and desserts"],"Easy Prep",["Wavy Potatoes","Thin Strips","Quick Peeling","Whisking Eggs"],"Julienne Peeler",[["Stainless Steel","All metal"],["Julienne Teeth","Thin strips"],["Metal Handle","Grooved grip"],["Easy to Clean","Wash and dry"]]))
FAM['d12b-clean']=F('BROOM-PNK',['أدوات تنظيف','للبيت كله'],['مكانس ناعمة وليف ومشابك غسيل','لبيت نظيف ومرتب'],
  'نظافة كل يوم',[('SCRUBBER6',2,'القدور'),('WIRERAGS',2,'الصحون'),('BROOM-BEG',2,'الأرضيات'),('PEGS',2,'حبل الغسيل')],
  'BROOM-PNK','رأس مكنسة ناعمة',[('شعر ناعم','يجمع الغبار'),('فتحة لولبية','تركب على العصا'),('لكل الأرضيات','بلاط ورخام'),('لونان','وردي وبيج')],
  ['أدوات تنظيف HABBAA للبيت','استخدامات أدوات التنظيف من HABBAA','مميزات رأس مكنسة HABBAA الناعمة'],
  E(["Cleaning Essentials","for the Whole Home"],["Soft brooms, scrubbers and clothes pegs","for a clean, tidy home"],"Clean Every Day",["Pots","Dishes","Floors","Washing Line"],"Soft Broom Head",[["Soft Bristles","Picks up dust"],["Threaded Socket","Fits the stick"],["All Floors","Tiles and marble"],["Two Colours","Pink and beige"]]))
FAM['d12b-dining']=F('CAKEPLATE-PNK',['سفرة وضيافة','بلمسة أنيقة'],['أطباق وشوك ذهبية وفنجان وشفاطات','للعزايم والحفلات'],
  'لكل مناسبة',[('PLATES-RND',2,'سفرة الفطور'),('CUTLERY-GLD12',2,'بوفيه الحفلة'),('CUP-CREAM',2,'القهوة'),('STRAWS4',2,'عصير الأطفال')],
  'CAKEPLATE-PNK','صحن حلا مع ملاعق',[('صحن وردي','بحواف مموجة'),('4 ملاعق','بنفس اللون'),('خفيف','أخف من الزجاج'),('للحلا','كيك وكنافة')],
  ['أدوات سفرة وضيافة HABBAA','استخدامات أدوات الضيافة من HABBAA','مميزات صحن حلا HABBAA مع ملاعق'],
  E(["Dining and Hosting","with Style"],["Plates, gold forks, a coffee cup and straws","for gatherings and parties"],"For Every Occasion",["Breakfast Table","Party Buffet","Coffee Time","Kids Juice"],"Dessert Plate with Spoons",[["Pink Plate","Wavy edges"],["4 Spoons","Matching colour"],["Lightweight","Lighter than glass"],["For Desserts","Cake and kunafa"]]))
FAM['d12b-baking']=F('AIRLINER-RD20',['الفرن والقلاية','والشوي'],['ورق قلاية هوائية وقوالب وأسياخ','طبخ أسهل وتنظيف أقل'],
  'من المطبخ للشواية',[('AIRLINER-SQ20',2,'قلاية هوائية'),('LOAFPAN3',2,'كيك مستطيل'),('SKEWER-LONG',2,'أسياخ طويلة'),('SKEWER-FLAT',2,'أسياخ مسطحة')],
  'AIRLINER-RD20','ورق قلاية هوائية',[('مقاسان','16 و20 سم'),('شكلان','مربع ودائري'),('صالح للطعام','مطلي بالسيليكون'),('تنظيف أقل','يحمي السلة')],
  ['أدوات الفرن والقلاية والشوي من HABBAA','استخدامات ورق القلاية والأسياخ من HABBAA','مميزات ورق القلاية الهوائية من HABBAA'],
  E(["Oven, Air Fryer","and Grill"],["Air fryer liners, loaf pans and skewers","easier cooking, less cleaning"],"From Kitchen to Grill",["Air Fryer","Loaf Cake","Long Skewers","Flat Skewers"],"Air Fryer Liners",[["Two Sizes","16 and 20 cm"],["Two Shapes","Square and round"],["Food Grade","Silicone coated"],["Less Cleaning","Protects the basket"]]))
FAM['d12b-home']=F('SCISSORS12',['مستلزمات البيت','عملية ومرتبة'],['مقصات ومفكات ومنشفة شعر وحصى زينة','لكل يوم في البيت'],
  'في كل ركن',[('SCISSORS12',2,'القص'),('SCREWDRIVER2',2,'الصيانة'),('HAIRTOWEL',2,'تجفيف الشعر'),('PEBBLES',2,'الزرع والديكور')],
  'SCISSORS12','مقصات 12 حبة',[('12 مقص','4 ألوان'),('ستانلس ستيل','قص نظيف'),('مقابض مغلفة','مريحة'),('عدد كبير','للبيت والمحل')],
  ['مستلزمات البيت من HABBAA','استخدامات مستلزمات البيت من HABBAA','مميزات مقصات HABBAA 12 حبة'],
  E(["Home Essentials","Practical and Tidy"],["Scissors, screwdrivers, a hair towel and pebbles","for every day at home"],"In Every Corner",["Cutting","Repairs","Drying Hair","Plants and Decor"],"Scissors 12 Pieces",[["12 Scissors","4 colours"],["Stainless Steel","Clean cuts"],["Coated Handles","Comfortable"],["Bulk Pack","Home and shop"]]))
FAM['d12b-frames']=F('FRAME-A4-WOOD',['برواز شهادة A4','ألوان جديدة'],['أبيض لامع وبني غامق وخشبي فاتح','يركب طولي أو عرضي'],
  'لشهاداتك وإنجازاتك',[('FRAME-A4-WHT',2,'أبيض لامع'),('FRAME-A4-BRN',2,'بني غامق'),('FRAME-A4-WOOD',2,'خشبي فاتح'),('FRAME-A4-WHT',3,'هدية تخرج')],
  'FRAME-A4-WOOD','برواز A4',[('مقاس A4','21 × 29.7 سم'),('واجهة شفافة','تحمي من الغبار'),('طولي أو عرضي','بالاتجاهين'),('3 ألوان','أبيض وبني وخشبي')],
  ['برواز شهادة HABBAA بألوان جديدة','استخدامات برواز HABBAA للشهادات','مميزات برواز HABBAA A4'],
  E(["A4 Certificate Frame","New Colours"],["White glitter, dark brown and light wood","hang vertical or horizontal"],"For Your Achievements",["White Glitter","Dark Brown","Light Wood","Graduation Gift"],"A4 Frame",[["A4 Size","21 x 29.7 cm"],["Clear Front","Dust protection"],["Vertical or Horizontal","Either way"],["3 Colours","White, brown and wood"]]))
FAM['d12b-candles']=F('NUMC-GOLD-3',['شموع وزينة كيك','لكل احتفال'],['شموع أرقام ذهبية وشموع طويلة وتوبر ألف مبروك','لأعياد الميلاد والتخرج'],
  'زيني الكيك',[('NUMC-CROWN-2',2,'رقم بتاج'),('CANDLE-WAVY6-GLD',2,'شموع متموجة'),('TOPPER-MABROOK',2,'ألف مبروك'),('CANDLE-OMBRE6-PRP',2,'تدرج بنفسجي')],
  'NUMC-GOLD-3','شموع أرقام ذهبية',[('أرقام','من 2 إلى 5'),('بتاج أو مجسمة','شكلان'),('عود تثبيت','في الكيك'),('تنبيه','لا تترك مشتعلة')],
  ['شموع وزينة كيك HABBAA','أشكال شموع وزينة الكيك من HABBAA','مميزات شموع الأرقام الذهبية من HABBAA'],
  E(["Candles and Toppers","for Every Celebration"],["Gold number candles, long candles and an Alf Mabrook topper","for birthdays and graduations"],"Decorate the Cake",["Crown Number","Wavy Candles","Alf Mabrook","Purple Ombre"],"Gold Number Candles",[["Numbers","2 to 5"],["Crown or 3D","Two styles"],["Cake Stick","Holds in the cake"],["Caution","Never leave unattended"]]))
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
