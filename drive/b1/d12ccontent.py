# -*- coding: utf-8 -*-
# Batch d12b listing content (AR + EN). Facts only from shop photos / agent FACTS.
D = {}
def d(sku, pt, price, ar_t, en_t, ar_b, en_b, ar_kw, en_kw, pack, short, color='متعدد الألوان', mat='بلاستيك', dims=(20,10,3), wt=0.2, n=1):
    D[sku] = dict(pt=pt, price=price, ar_title=ar_t, en_title=en_t, ar_b=ar_b, en_b=en_b, ar_kw=ar_kw, en_kw=en_kw,
                  pack=pack, short=short, color=color, mat=mat, dims=dims, wt=wt, n=n)


CANDLE_B = lambda ar, en: ([f'6 شموع: ست شموع {ar}.', 'للكيك: تثبت على الكيك بسهولة.', 'للمناسبات: أعياد الميلاد والتخرج والنجاح.',
                             'شكل أنيق: الجزء الحلزوني يلمع في الصور.', 'تنبيه: لا تترك الشموع مشتعلة دون مراقبة، وتحفظ بعيدا عن الأطفال.'],
                            [f'6 Candles: Six {en} candles.', 'For Cakes: Easy to place on any cake.', 'Occasions: Birthdays, graduations and celebrations.',
                             'Elegant Look: The spiral part shines in photos.', 'Caution: Never leave lit candles unattended; keep away from children.'])
for key, ar, en, col in (('BLU','حلزونية زرقاء معدنية','metallic blue spiral','أزرق'),('PNK','حلزونية وردية معدنية','metallic rose pink spiral','وردي'),
                         ('MAG','حلزونية بنفسجية معدنية','metallic magenta spiral','بنفسجي'),('RED','حلزونية حمراء معدنية','metallic red spiral','أحمر')):
    ab, eb = CANDLE_B(ar, en)
    d(f'HB-D12-CANDLE-SPIRAL6-{key}', 'CANDLE', 19.99,
      f'HABBAA شموع عيد ميلاد {ar} 6 قطع، شموع كيك طويلة للحفلات والمناسبات',
      f'HABBAA {en.title()} Birthday Candles 6 Pieces, Long Cake Candles for Parties and Celebrations',
      ab, eb, 'شموع عيد ميلاد شموع كيك شموع حلزونية شمع حفلات شموع تورتة زينة حفلات',
      'birthday candles spiral candles cake candles party candles long metallic candles',
      ('6 شموع', '6 candles'), ('شموع حلزونية', 'Spiral Candles'), color=col, dims=(18,8,2), wt=0.05, n=6)

d('HB-D12-PARINGSET3-GRN', 'KITCHEN_TOOL', 29.99,
  'HABBAA طقم تقشير 3 قطع أخضر فاتح، مقشرة Y وسكين فواكه قابلة للطي ومقص مطبخ',
  'HABBAA 3 Piece Prep Set Light Green, Y Peeler, Folding Fruit Knife and Kitchen Scissors',
  ['3 قطع: مقشرة Y وسكين فواكه تنطوي ومقص مطبخ.',
   'سكين تنطوي: النصل يدخل في المقبض للحفظ والرحلات.',
   'مقص مطبخ: للأعشاب والأكياس والخضار.',
   'لون أخضر فاتح: طقم بلون واحد مرتب.',
   'سهل التنظيف: يغسل باليد وينشف.'],
  ['3 Pieces: Y peeler, folding fruit knife and kitchen scissors.',
   'Folding Knife: Blade folds into the handle for storage and trips.',
   'Kitchen Scissors: For herbs, bags and vegetables.',
   'Light Green: Matching set in one colour.',
   'Easy to Clean: Hand wash and dry.'],
  'طقم تقشير مقشرة خضار سكين فواكه تنطوي مقص مطبخ ادوات مطبخ طقم مطبخ صغير',
  'peeler set folding fruit knife kitchen scissors paring set kitchen prep set',
  ('مقشرة + سكين تنطوي + مقص', 'Peeler + folding knife + scissors'), ('طقم تقشير 3 قطع', '3 Piece Prep Set'),
  color='أخضر', dims=(24,14,3), wt=0.2, n=3)

d('HB-D12-PLATES-FLW', 'PLATE', 49.99,
  'HABBAA طقم أطباق بلاستيك على شكل وردة لون كريمي مع ملاعق، أطباق قابلة لإعادة الاستخدام للحلا والحفلات',
  'HABBAA Flower Shaped Reusable Plastic Plates Set, Cream Colour with Matching Spoons for Desserts and Parties',
  ['طقم كامل: أطباق على شكل وردة مع ملاعق بنفس اللون.',
   'قابلة لإعادة الاستخدام: تغسل وتستعمل مرة ثانية.',
   'للحلا والضيافة: الكيك والمهلبية والفواكه.',
   'لون كريمي: يناسب أي سفرة.',
   'طريقة التنظيف: تغسل باليد بماء دافئ.'],
  ['Full Set: Flower shaped plates with matching spoons.',
   'Reusable: Wash and use again.',
   'Desserts and Hosting: Cake, pudding and fruit.',
   'Cream Colour: Suits any table.',
   'Care: Hand wash with warm water.'],
  'اطباق بلاستيك اطباق شكل وردة صحون حلا اطباق حفلات ملاعق بلاستيك اطباق كريمي',
  'flower plates reusable plastic plates dessert plates party plates with spoons',
  ('أطباق مع ملاعق', 'Plates with spoons'), ('أطباق شكل وردة', 'Flower Plates'),
  color='كريمي', dims=(24,24,8), wt=0.4, n=1)

d('HB-D12-SKEWER-BAMBOO', 'SKEWER', 24.99,
  'HABBAA أسياخ بامبو دائرية رفيعة، أعواد خشب طبيعي للشوي والكباب والفواكه',
  'HABBAA Round Bamboo Skewers, Natural Wooden Sticks for BBQ, Kebab and Fruit',
  ['ربطة أسياخ: أعواد بامبو طبيعي دائرية.',
   'طرف مدبب: يدخل في اللحم والخضار بسهولة.',
   'للشوي: الكباب والتكة والدجاج.',
   'للضيافة: أسياخ فواكه ومقبلات.',
   'للاستعمال مرة واحدة: نظيفة وجاهزة.'],
  ['Skewer Bundle: Natural round bamboo sticks.',
   'Pointed Tip: Easy through meat and vegetables.',
   'BBQ: Kebab, tikka and chicken.',
   'Serving: Fruit and appetizer skewers.',
   'Single Use: Clean and ready.'],
  'اسياخ شوي اسياخ خشب اسياخ بامبو اعواد شوي اسياخ كباب مستلزمات شواء',
  'bamboo skewers bbq skewers wooden skewers kebab sticks fruit skewers',
  ('ربطة أسياخ بامبو', 'Bundle of bamboo skewers'), ('أسياخ بامبو', 'Bamboo Skewers'),
  color='بيج', mat='بامبو', dims=(32,6,3), wt=0.15, n=1)

d('HB-D12-IHRAM', 'TOWEL', 69.99,
  'HABBAA إحرام للحج والعمرة قطعتين أبيض، قماش منشفة ناعم يمتص العرق، إزار ورداء للرجال',
  'HABBAA Ihram for Hajj and Umrah 2 Pieces White, Soft Towel Fabric, Izar and Rida for Men',
  ['قطعتين: إزار ورداء باللون الأبيض.',
   'قماش منشفة: ملمس ناعم يمتص العرق في الحر.',
   'للحج والعمرة: جاهز للسفر والميقات.',
   'سهل الحمل: يطوى في الشنطة بسهولة.',
   'طريقة الغسيل: يغسل قبل أول استخدام ويجفف في الهواء.'],
  ['2 Pieces: White izar and rida.',
   'Towel Fabric: Soft texture that absorbs sweat in the heat.',
   'Hajj and Umrah: Ready for travel and the miqat.',
   'Easy to Carry: Folds into any bag.',
   'Care: Wash before first use and air dry.'],
  'احرام احرام حج احرام عمرة احرام رجالي احرام منشفة مستلزمات الحج والعمرة',
  'ihram hajj umrah ihram towel ihram for men ihram set 2 pieces',
  ('إحرام قطعتين', '2 piece Ihram'), ('إحرام حج وعمرة', 'Hajj and Umrah Ihram'),
  color='أبيض', mat='قماش منشفة', dims=(35,28,8), wt=0.9, n=2)

BAN = ['مص','كس','لعن','بز','ثدي','علق','هور','جن','نيك','لسبو','فوهة','جماع','حاض','شفرة']
if __name__ == '__main__':
    import re
    bad = 0
    for k, v in D.items():
        txt = ' '.join([v['ar_title'], v['ar_kw'], v['pack'][0], v['short'][0]] + v['ar_b'])
        t = re.sub(r'[ً-ْ\s]', '', txt)
        for b in BAN:
            if b in t:
                bad += 1; i = t.find(b); print(k, b, t[max(0, i-8):i+8])
        if len(v['ar_title']) > 200 or len(v['en_title']) > 200: print('long', k)
    print(len(D), 'skus', bad, 'hits')
