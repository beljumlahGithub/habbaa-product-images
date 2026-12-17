import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HB_FONTS', '/home/claude/habbaa-product-images/pipeline/fonts')
import aplus_lib as L
from PIL import Image, ImageFilter, ImageOps
O='/home/claude/habbaa-product-images/aplus/'
S='/home/claude/habbaa-product-images/d14ap/sc/'
R='/home/claude/habbaa-product-images/d14ap/ref/'
def E(hh,hs,ut,ul,ft,ff): return {"hero":{"head":hh,"sub":hs},"uses":{"title":ut,"labels":ul},"feat":{"type":"list","title":ft,"feats":ff}}
FAM={}
FAM['d14-car']=dict(hero=('P69a',True),head=['سيارتك مرتبة','كل شي في مكانه'],sub=['منظم حاجب الشمس من القماش أو الجلد الصناعي','للبطاقات والنظارة والأوراق'],
 ut='رتب سيارتك',tiles=[('P68b','البطاقات'),('P69b','النظارة'),('P69a','جلد صناعي'),('P68a','القماش')],
 feat=('P68_0','منظم حاجب الشمس',[('جيب بسحاب','للأوراق والفواتير'),('جيب شبكي','للنظارة والأغراض الصغيرة'),('أماكن للبطاقات','وصول سريع'),('تثبيت بأحزمة','يلف حول حاجب الشمس')]),
 alt=['منظم حاجب الشمس HABBAA في السيارة','استخدامات منظمات حاجب الشمس HABBAA','مميزات منظم حاجب الشمس HABBAA'],
 en=E(["A Tidy Car","Everything in Its Place"],["Sun visor organizer in fabric or faux leather","for cards, sunglasses and papers"],"Organize Your Car",["Cards","Sunglasses","Faux Leather","Fabric"],"Sun Visor Organizer",[["Zipper Pocket","For papers and receipts"],["Mesh Pocket","For sunglasses and small items"],["Card Slots","Quick access"],["Strap Mount","Wraps around the sun visor"]]),
 alt_en=['HABBAA sun visor organizer in a car','HABBAA sun visor organizers in use','HABBAA sun visor organizer features'],
 skus=['HB-D14-P68-1','HB-D14-P68-2','HB-D14-P69-1','HB-D14-P69-2'])
FAM['d14-keys']=dict(hero=('P03b',False),head=['ميداليات مفاتيح','عملية وأنيقة'],sub=['ميدالية معدن فضية أو جلد أسود','بمشبك وحلقة للمفاتيح'],
 ut='مفاتيحك معك',tiles=[('P03a','الحزام'),('F02b','الشنطة'),('P03b','المدخل'),('F02a','المكتب')],
 feat=('P03_0','ميدالية مفاتيح معدن',[('مشبك دوار','يثبت بسهولة'),('حلقة مزدوجة','لفصل المفاتيح'),('معدن كروم','لون فضي لامع'),('خفيفة','تدخل في الجيب')]),
 alt=['ميدالية مفاتيح HABBAA على طاولة المدخل','استخدامات ميداليات مفاتيح HABBAA','مميزات ميدالية مفاتيح HABBAA المعدن'],
 en=E(["Keychains","Practical and Smart"],["Silver metal or black leather keychain","with a clip and key rings"],"Keep Your Keys Close",["Belt","Bag","Entryway","Desk"],"Metal Keychain",[["Swivel Clip","Hooks on easily"],["Double Ring","Keeps keys apart"],["Chrome Metal","Shiny silver"],["Light","Fits in a pocket"]]),
 alt_en=['HABBAA keychain on an entryway table','HABBAA keychains in use','HABBAA metal keychain features'],
 skus=['HB-D14-P03-3','HB-D14-P03-6','HB-D14-P03-12','HB-D14-F02-3','HB-D14-F02-6','HB-D14-F02-12'])
FAM['d14-care']=dict(hero=('P66a',True),head=['عناية يومية','طبيعية وسهلة'],sub=['ليفة ظهر سيزال وزجاجة زيت الشعر بمشط','للاستحمام وتوزيع زيت الشعر'],
 ut='روتينك اليومي',tiles=[('P66a','الحمام'),('P66b','الاسترخاء'),('P71a','زيت الشعر'),('P71b','التعبئة')],
 feat=('P66_0','ليفة ظهر سيزال',[('سيزال طبيعي','ألياف منسوجة'),('مقبضين','لتنظيف الظهر بسهولة'),('مقاس وسط','للاستعمال اليومي'),('سهلة التخزين','بحلقات من الحبل')]),
 alt=['ليفة ظهر سيزال HABBAA في الحمام','استخدامات منتجات HABBAA للحمام والشعر','مميزات ليفة ظهر سيزال HABBAA'],
 en=E(["Daily Care","Natural and Easy"],["Sisal back scrubber and hair oil comb bottle","for bath time and hair care"],"Your Care Routine",["Bathroom","Relax","Hair Oil","Refill"],"Sisal Back Scrubber",[["Natural Sisal","Woven fibres"],["Two Handles","Reach your back easily"],["Medium Size","For daily use"],["Easy to Store","Rope loops"]]),
 alt_en=['HABBAA sisal back scrubber in a bathroom','HABBAA care products in use','HABBAA sisal back scrubber features'],
 skus=['HB-D14-P66-2','HB-D14-P66-5','HB-D14-P71-3','HB-D14-P71-6','HB-D14-P71-12'])
FAM['d14-home']=dict(hero=('P01b',False),head=['أدوات البيت','والأعمال اليدوية'],sub=['علاقات بشفاط وأعواد خشب وكتر','للمطبخ والحمام والمشاريع'],
 ut='لكل استخدام',tiles=[('P01a','الحمام'),('P02b','الآيس كريم'),('P02a','الأعمال اليدوية'),('P57a','فتح الكراتين')],
 feat=('P01_0','علاقة حائط بشفاط',[('بدون تخريم','على البلاط والزجاج الأملس'),('قابلة لإعادة الاستخدام','تنفك وتتركب بسهولة'),('بلاستيك أبيض','شكل بسيط'),('للفوط والأدوات','في الحمام والمطبخ')]),
 alt=['علاقات حائط بشفاط HABBAA في المطبخ','استخدامات أدوات البيت HABBAA','مميزات علاقة الحائط بشفاط HABBAA'],
 en=E(["Home Tools","and Crafts"],["Suction hooks, wooden sticks and a cutter","for kitchen, bathroom and projects"],"Made for Every Use",["Bathroom","Ice Pops","Crafts","Opening Boxes"],"Suction Cup Wall Hook",[["No Drilling","On smooth tiles and glass"],["Reusable","Remove and refit easily"],["White Plastic","Simple look"],["Towels and Tools","Bathroom and kitchen"]]),
 alt_en=['HABBAA suction wall hooks in a kitchen','HABBAA home tools in use','HABBAA suction cup wall hook features'],
 skus=['HB-D14-P01-12','HB-D14-P01-24','HB-D14-P01-40','HB-D14-P02-100','HB-D14-P02-200','HB-D14-P02-500','HB-D14-P57-3','HB-D14-P57-6','HB-D14-P57-12'])

BLOCK=['جماع','مص','كس','لعن','بز','ثدي','علق','هور','جن','نيك','لسبو','فوهة','حاض','شفرة','سكين','سكاك','نصل','تيفال']
BLOCK_EN=['knife','blade','tefal']
def artexts(c):
    return c['head']+c['sub']+[c['ut']]+[l for _,l in c['tiles']]+[c['feat'][1]]+[x for f in c['feat'][2] for x in f]+c['alt']
bad=[]
for k,c in FAM.items():
    for t in artexts(c)+[''.join(artexts(c))]:
        s=re.sub(r'[\sً-ْـ]','',t); bad+=[(k,b,t[:30]) for b in BLOCK if b in s]
    e=(json.dumps(c['en'])+' '.join(c['alt_en'])).lower(); bad+=[(k,b,'en') for b in BLOCK_EN if b in e]
if bad: print('BLOCKED',bad); sys.exit(1)

def wide(name,mirror,k):
    im=Image.open(S+name+'.png').convert('RGB')
    if mirror: im=ImageOps.mirror(im)
    W,H=1464,600; sw=int(im.width*H/im.height); sc=im.resize((sw,H),Image.LANCZOS)
    bg=im.resize((W,int(im.height*W/im.width))).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(40))
    bg.paste(sc,(0,0)); out=f'/tmp/wide_{k}.jpg'; bg.save(out,quality=95); return out
def tile(name):
    im=Image.open(S+name+'.png').convert('RGB'); out=f'/tmp/t_{name}.jpg'; im.save(out,quality=94); return out
if __name__=="__main__" and "--check" not in sys.argv:
    os.makedirs('pro/en_copy/v2',exist_ok=True)
    for k in sys.argv[1:] or list(FAM):
        c=FAM[k]
        L.hero(wide(c['hero'][0],c['hero'][1],k),c['head'],c['sub'],O+f'{k}-1-hero',panel=True)
        L.uses([(tile(n),l) for n,l in c['tiles']],c['ut'],O+f'{k}-2-uses')
        L.features(R+c['feat'][0]+'.jpg',c['feat'][1],c['feat'][2],O+f'{k}-3-feat',photo='pad')
        json.dump(c['en'],open(f'pro/en_copy/v2/{k}.json','w'),ensure_ascii=False)
        print('done',k)
else: print('check ok')
