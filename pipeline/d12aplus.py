import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HB_FONTS', '/home/claude/habbaa-product-images/pipeline/fonts')
exec(open('aplus_b1.py').read().split("FAM = {")[0])
A='/home/claude/habbaa-product-images/drive/b1/ai/'
g=lambda s,n: f'{A}HB-D12-{s}_{n}.jpg'
def F(sku_hero, hero_ar, sub_ar, uses_title, tiles, feat_sku, feat_title, feats, alt, en):
    return dict(hero=(g(sku_hero,2),hero_ar,sub_ar), uses=(uses_title,[(g(s,n),l) for s,n,l in tiles]), feat=(g(feat_sku,1),feat_title,feats), alt=alt, en=en, panel=True)
FAM={}
FAM['d12-cutters']=F('CUTTER18-12',['قطاعات ورق','12 قطعة بالعبوة'],['شفرة تتجدد بفصل جزء منها','مقاس صغير 9 مم وكبير 18 مم'],
  'لكل مهمة قص',[('CUTTER18-12',3,'فتح الكراتين'),('CUTTER9-12',3,'أعمال يدوية'),('CUTTER9-12',4,'على المكتب'),('CUTTER18-12',4,'في المستودع')],
  'CUTTER18-12','قطاعات HABBAA',[('12 قطاعة','ألوان متنوعة في كل عبوة'),('شفرة بمنزلق','تتقدم وترجع بسهولة'),('حافة جديدة','بفصل جزء من الشفرة'),('مقاسان','9 مم و18 مم')],
  ['قطاعات ورق HABBAA لفتح الكراتين','استخدامات قطاعات HABBAA في البيت والمكتب','مميزات قطاعات HABBAA 12 قطعة'],
  {"hero":{"head":["Utility Knives","12 per Pack"],"sub":["Snap off a segment for a fresh edge","small 9 mm and large 18 mm"]},"uses":{"title":"For Every Cutting Job","labels":["Opening Cartons","Crafts","At the Office","In the Warehouse"]},
   "feat":{"type":"list","title":"HABBAA Utility Knives","feats":[["12 Knives","Assorted colours in every pack"],["Slider Blade","Slides out and back easily"],["Fresh Edge","Snap off a segment"],["Two Sizes","9 mm and 18 mm"]]}})
FAM['d12-knives']=F('KNIFESET5',['أدوات تقطيع','لمطبخ مرتب'],['سكاكين وألواح تقطيع وأطقم كاملة','للاستخدام اليومي في البيت'],
  'اختر ما يناسب مطبخك',[('KITSET6-PNK',2,'طقم مع لوح'),('TABLEKNIFE12-RED',2,'سكاكين مائدة'),('PARING6',2,'سكاكين فواكه'),('SERVE3',2,'طقم بامبو')],
  'KNIFESET5','طقم سكاكين 5 قطع',[('سكين طبخ','للحم والخضار'),('سكين صغيرة','للتقشير والفواكه'),('مقص وفتاحة','للمطبخ اليومي'),('مسن','يحافظ على حدة النصل')],
  ['أدوات تقطيع HABBAA في مطبخ منزلي','أطقم السكاكين وألواح التقطيع من HABBAA','مميزات طقم سكاكين HABBAA 5 قطع'],
  {"hero":{"head":["Cutting Tools","for a Tidy Kitchen"],"sub":["Knives, cutting boards and complete sets","for everyday home cooking"]},"uses":{"title":"Pick What Suits Your Kitchen","labels":["Set with Board","Table Knives","Paring Knives","Bamboo Set"]},
   "feat":{"type":"list","title":"5 Piece Knife Set","feats":[["Chef Knife","For meat and vegetables"],["Paring Knife","For peeling and fruit"],["Scissors and Opener","For daily kitchen jobs"],["Sharpening Steel","Keeps blades sharp"]]}})
FAM['d12-peelers']=F('CRINKLE2-GRN',['مقشرات ومبشرات','تحضير أسرع'],['أدوات تقشير وبشر وتقطيع','بلاستيك ملون أو ستانلس ستيل'],
  'تحضير الخضار بسهولة',[('YPEELER6',2,'مقشرات ملونة'),('FLATGRATER',2,'مبشرة مسطحة'),('PEELOPEN2',2,'مقشرة وفتاحة'),('PARINGSET3-PNK',2,'طقم 3 قطع')],
  'CRINKLE2-GRN','قطاعة متعرجة ومقشرة',[('قطاعة متعرجة','شرائح بطاطس مموجة'),('مقشرة Y','تقشير سريع'),('مقابض مريحة','بلاستيك أخضر'),('سهلة التنظيف','تغسل وتنشف')],
  ['مقشرات ومبشرات HABBAA في المطبخ','أدوات تقشير وبشر من HABBAA','مميزات قطاعة HABBAA المتعرجة مع مقشرة'],
  {"hero":{"head":["Peelers and Graters","Faster Prep"],"sub":["Peeling, grating and cutting tools","colourful plastic or stainless steel"]},"uses":{"title":"Easy Vegetable Prep","labels":["Colourful Peelers","Flat Grater","Peeler and Opener","3 Piece Set"]},
   "feat":{"type":"list","title":"Crinkle Cutter and Peeler","feats":[["Crinkle Cutter","Wavy potato chips"],["Y Peeler","Fast peeling"],["Comfortable Handles","Green plastic"],["Easy to Clean","Wash and dry"]]}})
FAM['d12-tools']=F('STRAINER4',['أدوات مطبخ','للاستخدام اليومي'],['مقص قوي ومناخل وأسياخ وملاعق عسل','أدوات بسيطة تسهل الطبخ والتقديم'],
  'في كل وجبة',[('KITSCISSORS',2,'مقص مطبخ'),('STRAINER4',3,'نخل الدقيق'),('SKEWER200',2,'أسياخ الشوي'),('HONEYDIP6',2,'ملعقة العسل')],
  'STRAINER4','منخل شبك 4 قطع',[('4 مقاسات','تدخل في بعض'),('شبك ناعم','للشاي والعصير والدقيق'),('مقبض طويل','بفتحة للتعليق'),('خفيفة','إطار بلاستيك أحمر')],
  ['أدوات مطبخ HABBAA للاستخدام اليومي','استخدامات أدوات مطبخ HABBAA','مميزات منخل HABBAA الشبك 4 قطع'],
  {"hero":{"head":["Kitchen Tools","for Everyday Use"],"sub":["Strong scissors, strainers, skewers and honey dippers","simple tools for cooking and serving"]},"uses":{"title":"At Every Meal","labels":["Kitchen Scissors","Sifting Flour","BBQ Skewers","Honey Dipper"]},
   "feat":{"type":"list","title":"Mesh Strainers 4 Pieces","feats":[["4 Sizes","Nest for storage"],["Fine Mesh","Tea, juice and flour"],["Long Handle","With hanging hole"],["Lightweight","Red plastic frame"]]}})
FAM['d12-baking']=F('MUFFIN6',['قوالب كب كيك','6 أكواب'],['طبقة غير لاصقة على حديد كربوني','قوالب دائرية أو على شكل وردة'],
  'حلى البيت بسهولة',[('MUFFIN6',3,'من الفرن'),('MUFFIN6-FLW',2,'قالب وردة'),('MUFFIN6',4,'تعبئة الخليط'),('MUFFIN6-FLW',3,'كيك صغير')],
  'MUFFIN6','صينية كب كيك',[('6 أكواب','كب كيك ومافن'),('غير لاصقة','الكيك يطلع بسهولة'),('حديد كربوني','قوية للفرن'),('شكلان','دائري ووردة')],
  ['قوالب كب كيك HABBAA غير لاصقة','استخدامات قوالب HABBAA في الفرن','مميزات صينية كب كيك HABBAA 6 أكواب'],
  {"hero":{"head":["Muffin Pans","6 Cups"],"sub":["Non stick coating on carbon steel","round or flower shaped cups"]},"uses":{"title":"Easy Home Baking","labels":["Out of the Oven","Flower Mould","Filling the Batter","Mini Cakes"]},
   "feat":{"type":"list","title":"Muffin Pan","feats":[["6 Cups","Cupcakes and muffins"],["Non Stick","Easy release"],["Carbon Steel","Sturdy in the oven"],["Two Shapes","Round and flower"]]}})
FAM['d12-bath']=F('SOAPBOX3',['مستلزمات الحمام','والسفر'],['علب صابون وليف وأغطية مقعد وفرشاة','لحمام مرتب ونظيف'],
  'نظافة وترتيب',[('BATHPUFF3',2,'ليفة استحمام'),('SEATCOVER40',2,'أغطية للسفر'),('TOILETBRUSH',2,'فرشاة الحمام'),('SOAPBOX3',3,'علبة صابون')],
  'SOAPBOX3','علب صابون بغطاء',[('3 علب','خوخي ونعناعي وأصفر'),('غطاء يقفل','للشنطة والسفر'),('نقش بارز','ورود ونجوم'),('سهلة التنظيف','تغسل بالماء')],
  ['مستلزمات حمام HABBAA','استخدامات مستلزمات الحمام من HABBAA','مميزات علب صابون HABBAA بغطاء'],
  {"hero":{"head":["Bathroom Essentials","and Travel"],"sub":["Soap boxes, bath puffs, seat covers and a brush","for a neat, clean bathroom"]},"uses":{"title":"Clean and Tidy","labels":["Bath Puff","Travel Seat Covers","Toilet Brush","Soap Box"]},
   "feat":{"type":"list","title":"Soap Boxes with Lids","feats":[["3 Boxes","Peach, mint and yellow"],["Closing Lid","For bag and travel"],["Embossed Lid","Flowers and stars"],["Easy to Clean","Rinse with water"]]}})
FAM['d12-hair']=F('HAIRSCISSORS3',['مقص شعر','للبيت والصالون'],['مقص قص ومقص تخفيف ومشط','لقص الشعر وترتيب الأطراف'],
  'قص سهل في البيت',[('HAIRSCISSORS3',2,'قص الأطفال'),('HAIRSCISSORS3',3,'تخفيف الشعر'),('HAIRSCISSORS3',4,'على التسريحة'),('HAIRSCISSORS3',5,'تهذيب الغرة')],
  'HAIRSCISSORS3','طقم مقص شعر',[('مقص قص','نصل ستانلس ستيل'),('مقص تخفيف','بأسنان لترتيب الأطراف'),('مشط','لتقسيم الشعر'),('للبيت والصالون','للكبار والأطفال')],
  ['طقم مقص شعر HABBAA','استخدامات مقص شعر HABBAA','مميزات طقم مقص شعر HABBAA 3 قطع'],
  {"hero":{"head":["Hair Scissors Set","Home and Salon"],"sub":["Cutting scissors, thinning scissors and comb","for haircuts and blending ends"]},"uses":{"title":"Easy Home Haircuts","labels":["Kids Haircut","Thinning","On the Vanity","Fringe Trim"]},
   "feat":{"type":"list","title":"Hair Scissors Set","feats":[["Cutting Scissors","Stainless blade"],["Thinning Scissors","Toothed for blending"],["Comb","For sectioning"],["Home and Salon","For adults and kids"]]}})
FAM['d12-frames']=F('FRAME-A4-BLK',['برواز شهادة A4','21 × 29.7 سم'],['واجهة شفافة تحمي الشهادة','يركب طولي أو عرضي'],
  'لشهاداتك وإنجازاتك',[('FRAME-A4-BLK',2,'على الحائط'),('FRAME-A4-GLD',3,'هدية تكريم'),('FRAME-A4-GLD',4,'في المكتب'),('FRAME-A4-BLK',3,'التخرج')],
  'FRAME-A4-BLK','برواز A4',[('مقاس A4','21 × 29.7 سم'),('واجهة شفافة','تحمي من الغبار'),('طولي أو عرضي','بالاتجاهين'),('لونان','أسود وذهبي')],
  ['برواز شهادة HABBAA مقاس A4','استخدامات برواز HABBAA للشهادات','مميزات برواز HABBAA A4'],
  {"hero":{"head":["A4 Certificate Frame","21 x 29.7 cm"],"sub":["Clear front protects the certificate","hang vertical or horizontal"]},"uses":{"title":"For Your Achievements","labels":["On the Wall","Award Gift","In the Office","Graduation"]},
   "feat":{"type":"list","title":"A4 Frame","feats":[["A4 Size","21 x 29.7 cm"],["Clear Front","Dust protection"],["Vertical or Horizontal","Either way"],["Two Colours","Black and gold"]]}})
FAM['d12-quran']=F('QURANSTAND',['حامل قرآن خشبي','بحفر القرآن الكريم'],['رسوم نباتية محفورة بالليزر','بلونين خشبي وأحمر'],
  'لركن القراءة',[('QURANSTAND',2,'جلسة القراءة'),('QURANSTAND',3,'في المجلس'),('QURANSTAND',4,'ركن رمضان'),('QURANSTAND',5,'مكتب الأطفال')],
  'QURANSTAND','حامل قرآن',[('حفر بالليزر','عبارة القرآن الكريم'),('لونان','خشب فاتح وطبقة حمراء'),('يتجمع بسهولة','لوحان متداخلان'),('هدية','لرمضان والمناسبات')],
  ['حامل قرآن خشبي من HABBAA','استخدامات حامل القرآن من HABBAA','مميزات حامل القرآن الخشبي من HABBAA'],
  {"hero":{"head":["Wooden Quran Stand","Laser Cut"],"sub":["Floral branches cut with a laser","two tones: light wood and red"]},"uses":{"title":"For Your Reading Corner","labels":["Reading Time","In the Majlis","Ramadan Corner","Kids Desk"]},
   "feat":{"type":"list","title":"Quran Stand","feats":[["Laser Cut","Al Quran Al Kareem calligraphy"],["Two Tones","Light wood and red layer"],["Easy Assembly","Two slotting panels"],["Gift","For Ramadan and occasions"]]}})
FAM['d12-candles']=F('CANDLE-GOLDWHT6',['شموع عيد ميلاد','6 شموع بالعبوة'],['حلزونية وطويلة ولامعة ومتدرجة','لكيك المناسبات والحفلات'],
  'لكل احتفال',[('CANDLE-SPIRAL6',2,'حلزونية فضية'),('CANDLE-OMBRE6',4,'تدرج ألوان'),('CANDLE-GLITTER6',2,'حمراء لامعة'),('CANDLE-GOLDWHT6',3,'ذهبي وأبيض')],
  'CANDLE-GOLDWHT6','شموع HABBAA',[('6 شموع','في كل عبوة'),('4 أشكال','حلزوني ولامع ومتدرج'),('تثبت بسهولة','على الكيك'),('تنبيه','لا تترك مشتعلة دون مراقبة')],
  ['شموع عيد ميلاد HABBAA على كيك','أشكال شموع HABBAA','مميزات شموع HABBAA 6 قطع'],
  {"hero":{"head":["Birthday Candles","6 per Pack"],"sub":["Spiral, long, glitter and ombre","for party and celebration cakes"]},"uses":{"title":"For Every Celebration","labels":["Silver Spiral","Ombre","Red Glitter","Gold and White"]},
   "feat":{"type":"list","title":"HABBAA Candles","feats":[["6 Candles","In every pack"],["4 Styles","Spiral, glitter and ombre"],["Easy to Place","On the cake"],["Caution","Never leave unattended"]]}})
from PIL import Image, ImageFilter, ImageDraw
def widesrc(p, k):
    im = Image.open(p).convert('RGB'); W, H = 1464, 600
    bg = im.resize((W, int(im.height * W / im.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
    sq = im.resize((H, H), Image.LANCZOS)
    m = Image.new('L', (H, H), 255); d = ImageDraw.Draw(m)
    for i in range(60): d.line([(H - 60 + i, 0), (H - 60 + i, H)], fill=int(255 * (1 - i / 60)))
    bg.paste(sq, (40, 0), m)
    out = f'/tmp/wide_{k}.jpg'; bg.save(out, quality=95); return out

BLOCK=['جماع','مص','كس','لعن','بز','ثدي','علق','هور','جن','نيك','لسبو','فوهة','حاض']
def texts(c):
    t=c['hero'][1]+c['hero'][2]+[c['uses'][0]]+[l for _,l in c['uses'][1]]+[c['feat'][1]]
    for x,y in c['feat'][2]: t+=[x,y]
    return t+c['alt']
bad=[(k,b,t) for k,c in FAM.items() for t in texts(c) for b in BLOCK if b in re.sub(r'[\sً-ْ]','',t)]
bad+=[(k,b) for k,c in FAM.items() for b in BLOCK if b in re.sub(r'[\sً-ْ]','',' '.join(c['hero'][1]+c['hero'][2]))]
if bad: print('BLOCKED',bad); sys.exit(1)
if __name__=='__main__':
    for k in sys.argv[1:] or list(FAM):
        c=FAM[k]
        L.hero(widesrc(c['hero'][0],k),c['hero'][1],c['hero'][2],O+f'{k}-1-hero',panel=c['panel'])
        L.uses(c['uses'][1],c['uses'][0],O+f'{k}-2-uses')
        L.features(c['feat'][0],c['feat'][1],c['feat'][2],O+f'{k}-3-feat',photo='pad')
        json.dump(c['en'],open(f'/home/claude/habbaa-product-images/pipeline/pro/en_copy/v2/{k}.json','w'),ensure_ascii=False)
        print('done',k)
