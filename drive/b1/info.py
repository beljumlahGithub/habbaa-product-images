# Infographic images 7 (features) and 8 (pack contents) for drive/b1 SKUs
import sys, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = '/home/claude/habbaa-product-images/drive/b1'
FD = '/home/claude/habbaa-product-images/pipeline/fonts'
exec(open(f'{B}/content.py').read())
S = 2000
BG = (247, 245, 241); PANEL = (255, 255, 255); INK = (30, 33, 38); SUB = (98, 102, 110); ACC = (176, 141, 87)
KW = dict(direction='rtl', language='ar')
_fc = {}
def F(w, s):
    if (w, s) not in _fc: _fc[(w, s)] = ImageFont.truetype(f'{FD}/Tajawal-{w}.ttf', s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[(w, s)]
def tl(d, s, f, rtl=True): return d.textlength(s, font=f, **(KW if rtl else {}))
def rtext(d, right, y, s, f, fill): d.text((right - tl(d, s, f), y), s, font=f, fill=fill, **KW)
def ctext(d, cx, y, s, f, fill, rtl=True): d.text((cx - tl(d, s, f, rtl) / 2, y), s, font=f, fill=fill, **(KW if rtl else {}))

PACK = {
 'FIRECUBE3': ('3 علب × 12 مكعب = 36 مكعب إشعال', '3 boxes x 12 cubes = 36 lighting cubes'),
 'FIRECUBE5': ('5 علب × 12 مكعب = 60 مكعب إشعال', '5 boxes x 12 cubes = 60 lighting cubes'),
 'JAR': ('12 برطمانا فارغا بأغطية سوداء: 3 من كل لون', '12 empty jars with black lids: 3 of each colour'),
 'IDHOLDER': ('حامل بطاقة واحد مع حبل رقبة أحمر', '1 ID card holder with red neck strap'),
 'SOCCERBALL': ('كرة فوم واحدة بلون عشوائي', '1 foam ball, assorted colour'),
 'CHOPSTICKS': ('زوج واحد من عيدان الأكل الخشبية', '1 pair of wooden chopsticks'),
 'PEN': ('قلم حبر جاف أزرق واحد', '1 blue ballpoint pen'),
 'SPRAY': ('عبوة بمضخة + عبوة رذاذ', '1 pump bottle + 1 mist spray bottle'),
 'BOARD': ('لوحة حروف عربية + قلم', 'Arabic letters board + marker pen'),
 'SAND': ('رمل ملون في سطل بمقبض وغطاء', 'Coloured sand in a bucket with handle and lid'),
 'WATERCOLOR12': ('12 لونا مائيا + فرشاة', '12 watercolours + 1 brush'),
 'POUCH-SEQ': ('شنطة كروس مطرزة بحبل طويل', 'Embroidered crossbody pouch with long cord'),
 'GRAD-STAND': ('ستاند تخرج بلوح طباشير', 'Graduation stand with chalkboard'),
 'FOAM-BBALL4': ('4 كرات سلة إسفنجية', '4 foam basketballs'),
 'BUTTONS-BOX': ('علبة بستة أقسام مع أزرار متنوعة', '6-compartment box with assorted buttons'),
 'LUNCHBOX-MONKEY': ('علبة طعام بغطاء ومشابك', 'Lunch box with clip lid'),
 'ANTILOST': ('سواران مبطنان + سلك حلزوني', '2 padded wrist bands + coiled cord'),
 'SEWING-SET': ('مقص، 5 بكرات خيط، متر، دبابيس أمان، كشتبانان، علبة إبر', 'Scissors, 5 threads, tape measure, safety pins, 2 thimbles, needle case'),
 'SHARPENER9': ('9 برايات: 3 وردي، 3 أصفر، 3 أزرق', '9 sharpeners: 3 pink, 3 yellow, 3 blue'),
 'BAGDISP-BONE': ('حافظة على شكل عظمة + 3 لفات أكياس', 'Bone dispenser + 3 bag rolls'),
}
SHORT = {
 'FIRECUBE3': ('مكعبات الإشعال', 'BBQ Lighting Cubes'),
 'FIRECUBE5': ('مكعبات الإشعال', 'BBQ Lighting Cubes'),
 'JAR': ('برطمانات فارغة', 'Empty Plastic Jars'),
 'IDHOLDER': ('حامل بطاقة', 'ID Card Holder'),
 'SOCCERBALL': ('كرة قدم فوم', 'Soft Foam Football'),
 'CHOPSTICKS': ('عيدان أكل خشبية', 'Wooden Chopsticks'),
 'PEN': ('قلم حبر جاف', 'Ballpoint Pen'),
 'SPRAY': ('عبوات قابلة للتعبئة', 'Refillable Bottles'),
 'BOARD': ('لوحة الحروف العربية', 'Arabic Alphabet Board'),
 'SAND': ('رمل ملون للأطفال', 'Coloured Play Sand'),
 'WATERCOLOR12': ('ألوان مائية 12 لونا', 'Watercolour Set 12 Colours'),
 'POUCH-SEQ': ('شنطة كروس مطرزة', 'Embroidered Crossbody Pouch'),
 'GRAD-STAND': ('ستاند التخرج', 'Graduation Message Stand'),
 'FOAM-BBALL4': ('كرات سلة إسفنجية', 'Foam Basketballs'),
 'BUTTONS-BOX': ('أزرار خياطة متنوعة', 'Assorted Sewing Buttons'),
 'LUNCHBOX-MONKEY': ('علبة طعام للأطفال', 'Kids Lunch Box'),
 'ANTILOST': ('حزام ضد الضياع', 'Anti Lost Wrist Link'),
 'SEWING-SET': ('طقم خياطة', 'Sewing Kit'),
 'SHARPENER9': ('برايات أقلام', 'Pencil Sharpeners'),
 'BAGDISP-BONE': ('حافظة أكياس', 'Bag Dispenser'),
}

def cut(p):
    im = Image.open(p).convert('RGB'); a = np.asarray(im).astype(int)
    m = a.min(axis=2) < 240; ys, xs = np.where(m)
    if len(xs) > 200: im = im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    a = np.asarray(im).astype(np.float32); alpha = np.clip((250 - a.min(axis=2)) * 255 / 22, 0, 255).astype(np.uint8)
    r = im.convert('RGBA'); r.putalpha(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.8))); return r

def place(c, im, box):
    x, y, w, h = box; r = min(w / im.width, h / im.height)
    im2 = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    c.alpha_composite(im2, (x + (w - im2.width) // 2, y + (h - im2.height) // 2))

def head(d, ar, en):
    rtext(d, S - 130, 110, 'HABBAA', F('ExtraBold', 40), ACC)
    rtext(d, S - 130, 165, ar, F('ExtraBold', 84), INK)
    d.text((130, 200), en, font=F('Medium', 44), fill=SUB)
    d.rectangle((S - 290, 285, S - 130, 293), fill=ACC)

def features(key, main, out):
    v = P[key]; c = Image.new('RGBA', (S, S), BG + (255,)); d = ImageDraw.Draw(c)
    head(d, 'المميزات', SHORT[key][1] + ' - Features')
    d.rounded_rectangle((130, 360, S - 130, 1000), 48, fill=PANEL)
    place(c, cut(main), (230, 400, S - 460, 560))
    cw, ch = (S - 260 - 40) // 2, 420
    for i in range(4):
        ar = v['ar_b'][i].split(':')[0].strip(); en = v['en_b'][i].split(':')[0].strip()
        col, row = i % 2, i // 2; x1 = S - 130 - col * (cw + 40); x0 = x1 - cw; y0 = 1050 + row * (ch + 40)
        d.rounded_rectangle((x0, y0, x1, y0 + ch), 40, fill=PANEL)
        cx, cy = x1 - 95, y0 + 100; d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=ACC)
        n = str(i + 1); fn = F('ExtraBold', 56); d.text((cx - d.textlength(n, font=fn) / 2, cy - 38), n, font=fn, fill=(255, 255, 255))
        f = F('Bold', 60)
        while tl(d, ar, f) > cw - 220 and f.size > 40: f = F('Bold', f.size - 4)
        rtext(d, x1 - 175, y0 + 65, ar, f, INK)
        fe = F('Medium', 44)
        while d.textlength(en, font=fe) > cw - 100 and fe.size > 30: fe = F('Medium', fe.size - 2)
        d.text((x1 - 50 - d.textlength(en, font=fe), y0 + 230), en, font=fe, fill=SUB)
    c.convert('RGB').save(out, quality=93)

def pack(key, main, out):
    c = Image.new('RGBA', (S, S), BG + (255,)); d = ImageDraw.Draw(c)
    head(d, 'محتويات العبوة', "What's in the pack")
    d.rounded_rectangle((130, 360, S - 130, 1480), 48, fill=PANEL)
    place(c, cut(main), (220, 420, S - 440, 1000))
    ar, en = PACK[key]
    f = F('ExtraBold', 70)
    while tl(d, ar, f) > S - 420 and f.size > 44: f = F('ExtraBold', f.size - 4)
    d.rounded_rectangle((180, 1560, S - 180, 1780), 44, fill=INK)
    ctext(d, S / 2, 1590, ar, f, (255, 255, 255))
    fe = F('Medium', 46)
    while d.textlength(en, font=fe) > S - 420 and fe.size > 30: fe = F('Medium', fe.size - 2)
    ctext(d, S / 2, 1690, en, fe, (225, 225, 225), rtl=False)
    c.convert('RGB').save(out, quality=93)

if __name__ == '__main__':
    import os
    SKUS = {'HB-B1-BOARD-PNK': 'BOARD', 'HB-B1-BOARD-GRN': 'BOARD', 'HB-B1-SAND-PNK': 'SAND', 'HB-B1-SAND-GRN': 'SAND'}
    for k in P:
        if k not in ('BOARD', 'SAND'): SKUS[('HB-B2-' if k in B2 else 'HB-B1-') + k] = k
    os.makedirs(f'{B}/final', exist_ok=True)
    only = sys.argv[1:]
    for sku, key in SKUS.items():
        if only and sku not in only: continue
        m = f'{B}/ai/{sku}_1.jpg'
        if not os.path.exists(m): print('no main', sku); continue
        features(key, m, f'{B}/ai/{sku}_7.jpg'); pack(key, m, f'{B}/ai/{sku}_8.jpg'); print('ok', sku)
