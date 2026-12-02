import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HB_FONTS', '/home/claude/habbaa-product-images/pipeline/fonts')
import aplus_lib as L
A = '/home/claude/habbaa-product-images/drive/b1/ai/'
O = '/home/claude/habbaa-product-images/aplus/'
a = lambda sku, n: f'{A}HB-B1-{sku}_{n}.jpg'

def fam(sku, hero, uses, feat, alt, en, hero_n=2, panel=True):
    return dict(sku=sku, hero=(a(sku, hero_n), hero[0], hero[1]), uses=(uses[0], [(a(sku, n), l) for n, l in uses[1]]),
                feat=(a(sku, 1), feat[0], feat[1]), alt=alt, en=en, panel=panel)

FAM = {
 'b1-board': fam('BOARD-PNK', (['الحروف العربية', 'بالصور والأسماء'], ['لوحة فيها 28 حرفا عربيا مع صور الحيوانات', 'وقلم مرفق لوقت التعلم في البيت والروضة']),
    ('تعلم ممتع كل يوم', [(2, 'في غرفة الطفل'), (3, 'مع الأهل'), (4, 'في الروضة'), (5, 'تدريب يومي')]),
    ('لوحة الحروف العربية', [('28 حرفا عربيا', 'كل حرف مع صورة حيوان واسمه'), ('قلم مرفق', 'لأنشطة التتبع والرسم'), ('إطار بلاستيكي', 'زواياه مغطاة وسهل الحمل'), ('لونان', 'وردي وأخضر')]),
    ['لوحة HABBAA لتعليم الحروف العربية في غرفة طفل', 'استخدامات لوحة HABBAA للحروف العربية', 'مميزات لوحة HABBAA للحروف العربية مع صور الحيوانات'],
    {"hero": {"head": ["Arabic Letters", "with Pictures and Names"], "sub": ["A board with 28 Arabic letters and animal pictures", "plus a marker pen for learning time at home and preschool"]},
     "uses": {"title": "Fun Learning Every Day", "labels": ["In the Kids Room", "With the Family", "At Preschool", "Daily Practice"]},
     "feat": {"type": "list", "title": "Arabic Alphabet Board", "feats": [["28 Arabic Letters", "Each letter with an animal picture and name"], ["Marker Pen Included", "For tracing and drawing activities"], ["Plastic Frame", "Covered corners, easy to carry"], ["Two Colours", "Pink and green"]]}}),
 'b1-sand': fam('SAND-PNK', (['رمل ملون', 'لأوقات لعب ممتعة'], ['رمل تشكيل بألوان زاهية في سطل بمقبض وغطاء', 'للعب الحسي والإبداعي في البيت']),
    ('ابن وشكل واستمتع', [(2, 'بناء القلاع'), (3, 'لعب حسي'), (4, 'في البيت'), (5, 'مع الإخوة')]),
    ('رمل ملون في سطل', [('ألوان زاهية', 'وردي وأخضر'), ('سطل بمقبض', 'سهل النقل من مكان لآخر'), ('غطاء يغلق', 'يبقى الرمل مرتبا بعد اللعب'), ('لعب إبداعي', 'ينمي خيال الطفل')]),
    ['رمل HABBAA الملون في سطل بمقبض على طاولة لعب', 'استخدامات رمل HABBAA الملون للأطفال', 'مميزات رمل HABBAA الملون في سطل بغطاء'],
    {"hero": {"head": ["Coloured Sand", "for Fun Play Time"], "sub": ["Bright model sand in a bucket with handle and lid", "for sensory and creative play at home"]},
     "uses": {"title": "Build, Shape and Enjoy", "labels": ["Sand Castles", "Sensory Play", "At Home", "With Siblings"]},
     "feat": {"type": "list", "title": "Coloured Sand in a Bucket", "feats": [["Bright Colours", "Pink and green"], ["Bucket with Handle", "Easy to carry around"], ["Closing Lid", "Keeps the sand together after play"], ["Creative Play", "Supports imagination"]]}}),
 'b1-water': fam('WATERCOLOR12', (['ألوان مائية', 'لأول لوحة يرسمها'], ['12 لونا مائيا مع فرشاة في علبة بلاستيك', 'للمدرسة والبيت والمبتدئين']),
    ('ارسم في كل مكان', [(2, 'حصة الفنون'), (3, 'الرسم في البيت'), (4, 'بطاقات التهنئة'), (5, 'دفتر التلوين')]),
    ('طقم ألوان مائية', [('12 لونا', 'ألوان أساسية وفاتحة وداكنة'), ('فرشاة مرفقة', 'ابدأ الرسم مباشرة'), ('علبة بغطاء شفاف', 'تدخل في الشنطة المدرسية'), ('سهلة الاستخدام', 'بلل الفرشاة وارسم')]),
    ['ألوان HABBAA المائية على طاولة رسم', 'استخدامات ألوان HABBAA المائية', 'مميزات طقم ألوان HABBAA المائية 12 لونا'],
    {"hero": {"head": ["Watercolours", "for the First Painting"], "sub": ["12 watercolours with a brush in a plastic case", "for school, home and beginners"]},
     "uses": {"title": "Paint Anywhere", "labels": ["Art Class", "Painting at Home", "Greeting Cards", "Colouring Book"]},
     "feat": {"type": "list", "title": "Watercolour Paint Set", "feats": [["12 Colours", "Basic, light and dark shades"], ["Brush Included", "Start painting right away"], ["Clear Lid Case", "Fits in a school bag"], ["Easy to Use", "Wet the brush and paint"]]}}),
 'b1-pouch': fam('POUCH-SEQ', (['شنطة كروس', 'بتطريز ملون'], ['شنطة صغيرة بترتر أخضر ونقشة وردة مطرزة', 'مع حبل طويل للجوال والفلوس والمفاتيح']),
    ('لطلعاتك اليومية', [(2, 'في السوق'), (3, 'الزيارات'), (4, 'للجوال والفلوس'), (5, 'إطلالة ملونة')]),
    ('شنطة كروس مطرزة', [('ترتر وتطريز', 'ترتر أخضر ووردة ملونة'), ('حبل طويل', 'تحمل كروس أو على الكتف'), ('صغيرة وخفيفة', 'للجوال والبطاقات والمفاتيح'), ('فكرة هدية', 'للبنات والنساء')]),
    ['شنطة HABBAA الكروس المطرزة بالترتر', 'استخدامات شنطة HABBAA الكروس الصغيرة', 'مميزات شنطة HABBAA الكروس المطرزة'],
    {"hero": {"head": ["Crossbody Pouch", "with Colourful Embroidery"], "sub": ["Small bag with green sequins and an embroidered flower", "plus a long cord for your phone, cash and keys"]},
     "uses": {"title": "For Your Daily Outings", "labels": ["At the Market", "Family Visits", "Phone and Cash", "Colourful Look"]},
     "feat": {"type": "list", "title": "Embroidered Crossbody Pouch", "feats": [["Sequins and Embroidery", "Green sequins and a colourful flower"], ["Long Cord", "Wear it crossbody or on the shoulder"], ["Small and Light", "For phone, cards and keys"], ["Gift Idea", "For girls and women"]]}}),
 'b1-grad': fam('GRAD-STAND', (['ألف مبروك', 'للخريج الغالي'], ['ستاند تخرج بلوح طباشير صغير وقبعة التخرج', 'اكتب عليه اسم الخريج أو سنة التخرج']),
    ('زينة حفلة التخرج', [(2, 'طاولة الحلويات'), (3, 'على المكتب'), (4, 'مع الهدية'), (5, 'استقبال الضيوف')]),
    ('ستاند التخرج', [('لوح طباشير', 'لاسم الخريج أو رسالة قصيرة'), ('قبعة التخرج', 'مع عبارة ألف مبروك'), ('حامل حلزوني', 'يرفع اللوح فوق القاعدة'), ('تذكار جميل', 'يبقى على المكتب بعد الحفلة')]),
    ['ستاند تخرج HABBAA على طاولة حفلة التخرج', 'استخدامات ستاند تخرج HABBAA', 'مميزات ستاند تخرج HABBAA بلوح طباشير'],
    {"hero": {"head": ["Alf Mabrook", "to Our Graduate"], "sub": ["Graduation stand with a small chalkboard and cap", "write the graduate's name or the year on it"]},
     "uses": {"title": "Graduation Party Decor", "labels": ["Dessert Table", "On the Desk", "With the Gift", "Welcome Table"]},
     "feat": {"type": "list", "title": "Graduation Stand", "feats": [["Chalkboard", "For the name or a short message"], ["Graduation Cap", "With the words Alf Mabrook"], ["Spiral Holder", "Holds the board above the base"], ["Keepsake", "Stays on the desk after the party"]]}}),
 'b1-bball': fam('FOAM-BBALL4', (['كرات سلة', 'إسفنجية ناعمة'], ['4 كرات بنقشة كرة السلة بألوان متنوعة', 'للعب الهادئ داخل البيت']),
    ('العب في كل مكان', [(2, 'غرفة الألعاب'), (3, 'كرة ضغط لليد'), (4, 'في الحوش'), (5, 'ترتيب سهل')]),
    ('كرات سلة إسفنجية', [('4 كرات', 'ألوان متنوعة في عبوة واحدة'), ('إسفنجية ناعمة', 'خفيفة على اليد'), ('ألعاب متعددة', 'رمي والتقاط ودحرجة'), ('توزيعات', 'للحفلات والمكافآت')]),
    ['كرات سلة HABBAA الإسفنجية في غرفة ألعاب', 'استخدامات كرات HABBAA الإسفنجية', 'مميزات كرات سلة HABBAA الإسفنجية 4 قطع'],
    {"hero": {"head": ["Foam Basketballs", "Soft and Light"], "sub": ["4 basketball-pattern balls in assorted colours", "for gentle indoor play"]},
     "uses": {"title": "Play Anywhere", "labels": ["Playroom", "Hand Squeeze Ball", "In the Courtyard", "Easy Tidy Up"]},
     "feat": {"type": "list", "title": "Foam Basketballs", "feats": [["4 Balls", "Assorted colours in one pack"], ["Soft Foam", "Light in the hand"], ["Many Games", "Throw, catch and roll"], ["Party Favours", "For parties and rewards"]]}}),
 'b1-buttons': fam('BUTTONS-BOX', (['أزرار خياطة', 'مرتبة في علبة'], ['أزرار متنوعة بألوان ومقاسات مختلفة', 'في علبة شفافة بستة أقسام']),
    ('زر مناسب لكل قطعة', [(2, 'تبديل زر القميص'), (3, 'درج الخياطة'), (4, 'اختيار سهل'), (5, 'زاوية الأشغال')]),
    ('أزرار خياطة متنوعة', [('ألوان متعددة', 'أحمر وكريمي وأزرق ورمادي وكحلي وبنفسجي'), ('مقاسات مختلفة', 'صغيرة وكبيرة'), ('علبة 6 أقسام', 'تبقى الأزرار مرتبة'), ('للإصلاح والأشغال', 'الملابس والمشاريع المدرسية')]),
    ['أزرار خياطة HABBAA في علبة شفافة على طاولة خياطة', 'استخدامات أزرار HABBAA المتنوعة', 'مميزات علبة أزرار HABBAA بستة أقسام'],
    {"hero": {"head": ["Sewing Buttons", "Sorted in a Box"], "sub": ["Assorted buttons in different colours and sizes", "in a clear box with six compartments"]},
     "uses": {"title": "A Button for Every Piece", "labels": ["Shirt Button Repair", "Sewing Drawer", "Easy to Pick", "Craft Corner"]},
     "feat": {"type": "list", "title": "Assorted Sewing Buttons", "feats": [["Many Colours", "Red, cream, blue, grey, navy and purple"], ["Different Sizes", "Small and large"], ["6 Compartment Box", "Keeps buttons sorted"], ["Repairs and Crafts", "Clothes and school projects"]]}}),
 'b1-lunch': fam('LUNCHBOX-MONKEY', (['علبة طعام', 'برسمة قرد لطيفة'], ['علبة وردية بغطاء ومشبكين جانبيين', 'لوجبات المدرسة والحضانة والنزهات']),
    ('وجبة جاهزة في كل مكان', [(2, 'المدرسة'), (3, 'النزهات'), (4, 'سناك صحي'), (5, 'الحضانة')]),
    ('علبة طعام للأطفال', [('رسمة قرد', 'طيور وبيت عصافير وورود'), ('غطاء بمشابك', 'مشبكان جانبيان للغطاء'), ('شكل مربع', 'للساندويتش والفواكه'), ('تنظيف سهل', 'ماء دافئ وصابون خفيف')]),
    ['علبة طعام HABBAA للأطفال برسمة قرد على طاولة مدرسة', 'استخدامات علبة طعام HABBAA للأطفال', 'مميزات علبة طعام HABBAA الوردية'],
    {"hero": {"head": ["Kids Lunch Box", "with a Cute Monkey"], "sub": ["Pink box with a lid and two side clips", "for school, nursery and picnic meals"]},
     "uses": {"title": "A Ready Meal Anywhere", "labels": ["School", "Picnics", "Snack Time", "Nursery"]},
     "feat": {"type": "list", "title": "Kids Lunch Box", "feats": [["Monkey Print", "Birds, a birdhouse and flowers"], ["Clip Lid", "Two side clips on the lid"], ["Square Shape", "For sandwiches and fruit"], ["Easy Cleaning", "Warm water and mild soap"]]}}),
 'b1-antilost': fam('ANTILOST', (['طفلك', 'قريب منك دائما'], ['سواران مبطنان يربط بينهما سلك حلزوني', 'للأسواق والمطارات والأماكن المزدحمة']),
    ('معك في كل مشوار', [(2, 'في المول'), (3, 'في المطار'), (4, 'سهل التركيب'), (5, 'في النزهة')]),
    ('حزام ضد الضياع', [('سواران مبطنان', 'واحد لك وواحد للطفل'), ('سلك حلزوني', 'يمتد ويرجع بمرونة'), ('سوار دوار 360', 'لا يلتف على يد الطفل'), ('إغلاق بلاصق', 'قابل للتعديل على المعصم')]),
    ['حزام HABBAA ضد الضياع يربط الأب بطفله في المول', 'استخدامات حزام HABBAA ضد الضياع', 'مميزات حزام HABBAA ضد الضياع للأطفال'],
    {"hero": {"head": ["Keep Your Child", "Close to You"], "sub": ["Two padded wrist bands joined by a coiled cord", "for markets, airports and crowded places"]},
     "uses": {"title": "With You on Every Trip", "labels": ["At the Mall", "At the Airport", "Easy to Fasten", "On Outings"]},
     "feat": {"type": "list", "title": "Anti Lost Wrist Link", "feats": [["Two Padded Bands", "One for you, one for the child"], ["Coiled Cord", "Stretches and returns"], ["360 Rotating Band", "Does not twist the child's arm"], ["Hook and Loop", "Adjustable on the wrist"]]}}),
 'b1-sewing': fam('SEWING-SET', (['طقم خياطة', 'لكل إصلاح سريع'], ['مقص و5 بكرات خيط ومتر قياس ودبابيس أمان', 'وكشتبانان وعلبة إبر للبيت والسفر']),
    ('إصلاح سريع في أي وقت', [(2, 'تثبيت زر'), (3, 'إدخال الخيط'), (4, 'ملابس المدرسة'), (5, 'زاوية الخياطة')]),
    ('طقم خياطة صغير', [('5 بكرات خيط', 'خمسة ألوان مختلفة'), ('مقص صغير', 'لقص الخيوط والقماش'), ('متر ودبابيس', 'للقياس والتثبيت'), ('علبة إبر', 'مع كشتبانين')]),
    ['طقم خياطة HABBAA على طاولة مع قميص', 'استخدامات طقم خياطة HABBAA', 'مميزات طقم خياطة HABBAA الصغير'],
    {"hero": {"head": ["Sewing Kit", "for Every Quick Fix"], "sub": ["Scissors, 5 thread spools, a tape measure and safety pins", "plus 2 thimbles and a needle case for home and travel"]},
     "uses": {"title": "Quick Repairs Any Time", "labels": ["Sewing a Button", "Threading a Needle", "School Clothes", "Sewing Corner"]},
     "feat": {"type": "list", "title": "Mini Sewing Kit", "feats": [["5 Thread Spools", "Five different colours"], ["Small Scissors", "For thread and fabric"], ["Tape and Pins", "For measuring and holding"], ["Needle Case", "With 2 thimbles"]]}}),
 'b1-sharp': fam('SHARPENER9', (['برايات أقلام', 'لكل مقلمة'], ['9 برايات بفتحة واحدة وشفرة معدنية', 'بالألوان الوردي والأصفر والأزرق']),
    ('للمدرسة والبيت', [(2, 'على المكتب'), (3, 'وقت الرسم'), (4, 'العودة للمدرسة'), (5, 'في الفصل')]),
    ('برايات أقلام 9 قطع', [('9 برايات', '3 وردي و3 أصفر و3 أزرق'), ('شفرة معدنية', 'لبري الأقلام العادية'), ('شكل مريح', 'سهل الإمساك للأطفال'), ('تكفي للجميع', 'لكل مقلمة ودرج')]),
    ['برايات أقلام HABBAA الملونة على مكتب طفل', 'استخدامات برايات HABBAA', 'مميزات برايات أقلام HABBAA 9 قطع'],
    {"hero": {"head": ["Pencil Sharpeners", "for Every Pencil Case"], "sub": ["9 single-hole sharpeners with a metal blade", "in pink, yellow and blue"]},
     "uses": {"title": "For School and Home", "labels": ["On the Desk", "Drawing Time", "Back to School", "In the Classroom"]},
     "feat": {"type": "list", "title": "Pencil Sharpeners 9 Pieces", "feats": [["9 Sharpeners", "3 pink, 3 yellow, 3 blue"], ["Metal Blade", "For standard pencils"], ["Comfortable Shape", "Easy for kids to hold"], ["Enough to Share", "One for every pencil case"]]}}),
 'b1-bagdisp': fam('BAGDISP-BONE', (['حافظة أكياس', 'دائما معك'], ['حافظة على شكل عظمة مع 3 لفات أكياس', 'تثبت بمشبك في الشنطة أو العربية']),
    ('عملية في كل طلعة', [(2, 'عربية الطفل'), (3, 'شنطة الحفاضات'), (4, 'كيس واحد في كل مرة'), (5, 'لفات احتياطية')]),
    ('حافظة أكياس', [('3 لفات أكياس', 'مع الحافظة'), ('مشبك وحزام', 'للشنطة والعربية'), ('سحب سهل', 'كيس واحد في كل مرة'), ('إعادة تعبئة', 'ضع لفة جديدة عند الانتهاء')]),
    ['حافظة أكياس HABBAA على عربية طفل', 'استخدامات حافظة أكياس HABBAA', 'مميزات حافظة أكياس HABBAA على شكل عظمة'],
    {"hero": {"head": ["Bag Dispenser", "Always with You"], "sub": ["Bone-shaped dispenser with 3 bag rolls", "clips onto a bag or stroller"]},
     "uses": {"title": "Handy on Every Outing", "labels": ["On the Stroller", "Nappy Bag", "One Bag at a Time", "Spare Rolls"]},
     "feat": {"type": "list", "title": "Bag Dispenser", "feats": [["3 Bag Rolls", "Included with the dispenser"], ["Clip and Strap", "For bags and strollers"], ["Easy Pull", "One bag at a time"], ["Refillable", "Load a new roll when empty"]]}}),
}

a2 = lambda sku, n: f'{A}HB-B2-{sku}_{n}.jpg'
def fam2(sku, hero, uses, feat, alt, en, hero_n=2, panel=True):
    return dict(sku=sku, hero=(a2(sku, hero_n), hero[0], hero[1]), uses=(uses[0], [(a2(sku, n), l) for n, l in uses[1]]),
                feat=(a2(sku, 1), feat[0], feat[1]), alt=alt, en=en, panel=panel)
FAM.update({
 'b2-idholder': fam2('IDHOLDER', (['حامل بطاقة', 'مع حبل رقبة'], ['حامل عمودي بإطار أحمر ونافذة شفافة', 'لبطاقة الموظف والطالب والزائر']),
    ('بطاقتك دايم ظاهرة', [(2, 'على المكتب'), (3, 'على الكرسي'), (4, 'حول الرقبة'), (5, 'في الفعاليات')]),
    ('حامل بطاقة عمودي', [('نافذة شفافة', 'البطاقة واضحة وسهلة الإبراز'), ('حبل رقبة أحمر', 'مثبت بمشبك أبيض'), ('إطار أحمر', 'حامل بلاستيك أبيض'), ('قطعة واحدة', 'حامل واحد مع حبله')]),
    ['حامل بطاقة HABBAA العمودي مع حبل رقبة أحمر', 'استخدامات حامل بطاقة HABBAA في العمل والمدرسة', 'مميزات حامل بطاقة HABBAA بنافذة شفافة'],
    {"hero": {"head": ["ID Card Holder", "with Neck Strap"], "sub": ["Vertical holder with red frame and clear window", "for employee, student and visitor cards"]},
     "uses": {"title": "Your Card Always on Show", "labels": ["At the Desk", "On the Chair", "Around the Neck", "At Events"]},
     "feat": {"type": "list", "title": "Vertical Card Holder", "feats": [["Clear Window", "Card easy to see and show"], ["Red Neck Strap", "Attached with a white clip"], ["Red Frame", "White plastic holder"], ["Single Piece", "1 holder with its strap"]]}}),
 'b2-soccerball': fam2('SOCCERBALL', (['كرة قدم فوم', 'ناعمة للأطفال'], ['كرة خفيفة بنقشة كرة القدم', 'بحجم كف اليد للعب داخل البيت']),
    ('لعب آمن داخل البيت', [(2, 'في الصالة'), (3, 'في الحديقة'), (4, 'غرفة الأطفال'), (5, 'وقت اللعب')]),
    ('كرة قدم فوم', [('خامة ناعمة', 'فوم خفيف'), ('بحجم الكف', 'تناسب يد الطفل'), ('نقشة كرة القدم', 'بألوان متنوعة'), ('قطعة واحدة', 'لون عشوائي')]),
    ['كرة قدم فوم ناعمة من HABBAA', 'استخدامات كرة HABBAA الفوم داخل البيت', 'مميزات كرة HABBAA الفوم بنقشة كرة القدم'],
    {"hero": {"head": ["Soft Foam Football", "for Kids"], "sub": ["A light ball with a football print", "palm size for indoor play"]},
     "uses": {"title": "Soft Play Indoors", "labels": ["Living Room", "In the Garden", "Kids Room", "Play Time"]},
     "feat": {"type": "list", "title": "Foam Football", "feats": [["Soft Material", "Light foam"], ["Palm Size", "Fits small hands"], ["Football Print", "Assorted colours"], ["Single Piece", "Random colour"]]}}),
 'b2-chopsticks': fam2('CHOPSTICKS', (['عيدان أكل خشبية', 'بنقشة الورود'], ['زوج واحد بورود حمراء وأوراق خضراء', 'للأرز والنودلز والسوشي']),
    ('سفرة بلمسة جميلة', [(2, 'مع النودلز'), (3, 'مع الأرز'), (4, 'مع السوشي'), (5, 'وقت الطبخ')]),
    ('عيدان أكل خشبية', [('زوج واحد', 'عودان خشب'), ('نقشة ورود', 'حمراء بأوراق خضراء'), ('أطراف خشبية', 'خشب طبيعي'), ('لإعادة الاستخدام', 'تغسل باليد')]),
    ['عيدان أكل خشبية من HABBAA بنقشة ورود حمراء', 'استخدامات عيدان HABBAA مع الأكلات الآسيوية', 'مميزات عيدان HABBAA الخشبية'],
    {"hero": {"head": ["Wooden Chopsticks", "with Rose Print"], "sub": ["One pair with red roses and green leaves", "for rice, noodles and sushi"]},
     "uses": {"title": "A Pretty Touch at the Table", "labels": ["With Noodles", "With Rice", "With Sushi", "While Cooking"]},
     "feat": {"type": "list", "title": "Wooden Chopsticks", "feats": [["One Pair", "Two wooden sticks"], ["Rose Print", "Red roses, green leaves"], ["Wooden Tips", "Natural wood"], ["Reusable", "Wash by hand"]]}}),
 'b2-pen': fam2('PEN', (['قلم حبر جاف', 'أزرق'], ['جسم شفاف وغطاء أزرق بمشبك', 'للمدرسة والمكتب والبيت']),
    ('للكتابة كل يوم', [(2, 'في البيت'), (3, 'في المكتب'), (4, 'في الجيب'), (5, 'في المدرسة')]),
    ('قلم حبر جاف', [('حبر أزرق', 'للكتابة اليومية'), ('جسم شفاف', 'يوضح كمية الحبر'), ('غطاء بمشبك', 'يحمي رأس القلم'), ('قطعة واحدة', 'قلم واحد')]),
    ['قلم حبر جاف أزرق من HABBAA بجسم شفاف', 'استخدامات قلم HABBAA في المدرسة والمكتب', 'مميزات قلم HABBAA الأزرق'],
    {"hero": {"head": ["Blue Ballpoint Pen", "Clear Barrel"], "sub": ["Clear body with a blue cap and clip", "for school, office and home"]},
     "uses": {"title": "For Everyday Writing", "labels": ["At Home", "At the Office", "In the Pocket", "At School"]},
     "feat": {"type": "list", "title": "Ballpoint Pen", "feats": [["Blue Ink", "For everyday writing"], ["Clear Barrel", "Shows the ink level"], ["Cap with Clip", "Protects the tip"], ["Single Piece", "1 pen"]]}}),
 'b2-spray': fam2('SPRAY', (['عبوات قابلة للتعبئة', 'مضخة ورذاذ'], ['عبوة بمضخة وعبوة رذاذ باللون الوردي', 'للوشن والتونر وماء الشعر']),
    ('عبوتين لكل استخدام', [(2, 'على التسريحة'), (3, 'في شنطة السفر'), (4, 'رذاذ للنباتات'), (5, 'مضخة للوشن')]),
    ('عبوات وردية', [('عبوتان', 'مضخة ورذاذ'), ('قابلة للتعبئة', 'عبوات فارغة'), ('رأس أبيض', 'مضخة وبخاخ'), ('السعة', 'من 150 إلى 250 مل تقريبا')]),
    ['عبوتا HABBAA الورديتان بمضخة ورذاذ', 'استخدامات عبوات HABBAA القابلة للتعبئة', 'مميزات عبوات HABBAA بمضخة ورذاذ'],
    {"hero": {"head": ["Refillable Bottles", "Pump and Mist"], "sub": ["One pump bottle and one mist bottle in pink", "for lotion, toner and hair water"]},
     "uses": {"title": "Two Bottles, Many Uses", "labels": ["On the Vanity", "In the Travel Bag", "Mist for Plants", "Pump for Lotion"]},
     "feat": {"type": "list", "title": "Pink Bottles", "feats": [["2 Bottles", "Pump and mist"], ["Refillable", "Empty bottles"], ["White Heads", "Pump and sprayer"], ["Capacity", "About 150 to 250 ml"]]}}),
 'b2-jar': fam2('JAR', (['برطمانات فارغة', '12 قطعة'], ['برطمانات بلاستيك بأغطية سوداء', 'بأربعة ألوان هادئة، 3 من كل لون']),
    ('ترتيب أسهل لأغراضك', [(2, 'رف الحمام'), (3, 'على التسريحة'), (4, 'شنطة السفر'), (5, 'على المكتب')]),
    ('برطمانات بلاستيك', [('12 برطمان', '3 من كل لون'), ('ألوان هادئة', 'كريمي ووردي وأزرق وبنفسجي'), ('أغطية سوداء', 'تلف وتقفل'), ('فارغة', 'قابلة لإعادة التعبئة')]),
    ['برطمانات HABBAA الفارغة 12 قطعة بأغطية سوداء', 'استخدامات برطمانات HABBAA في البيت والسفر', 'مميزات برطمانات HABBAA الملونة'],
    {"hero": {"head": ["Empty Plastic Jars", "12 Pieces"], "sub": ["Plastic jars with black lids", "in four pastel colours, 3 of each"]},
     "uses": {"title": "Easier Organising", "labels": ["Bathroom Shelf", "On the Vanity", "Travel Bag", "On the Desk"]},
     "feat": {"type": "list", "title": "Plastic Jars", "feats": [["12 Jars", "3 of each colour"], ["Pastel Colours", "Cream, pink, blue, mauve"], ["Black Lids", "Screw on to close"], ["Empty", "Refillable"]]}}),
})

a3 = lambda sku, n: f'{A}{sku}_{n}.jpg'
FAM['royal-set'] = dict(sku='HB-ROYAL-ROYAL-STR', hero=(a3('HB-ROYAL-ROYAL-STR', 2), ['الطقم الملكي', 'مفارش فندقية'], ['قطن 100% أبيض سادة أو مقلم', 'لسرير كينج 180×200 سم']),
  uses=('تفاصيل بطابع الفنادق', [(a3('HB-ROYAL-ROYAL-STR', 3), 'كيس لحاف مقلم'), (a3('HB-ROYAL-ROYAL-PLN', 3), 'قطن سادة'), (a3('HB-ROYAL-ROYAL-PLN', 4), 'شرشف بمطاط'), (a3('HB-ROYAL-ROYAL-PLN', 5), 'واقي مرتبة')]),
  feat=(a3('HB-ROYAL-ROYAL-STR', 1), 'ثلاثة مستويات', [('الأساسي', 'كيس لحاف وشرشف و2 كيس مخدة'), ('الوسط', 'الأساسي مع حشوة وواقي مرتبة'), ('الملكي', 'الوسط مع 2 مخدة'), ('المقاسات', 'لحاف 240×260 وشرشف 180×200×35')]),
  alt=['الطقم الملكي من HABBAA مفارش فندقية قطن 100% لسرير كينج', 'تفاصيل الطقم الملكي من HABBAA: كيس لحاف وشرشف بمطاط وواقي مرتبة', 'مستويات الطقم الملكي من HABBAA: أساسي ووسط وملكي'],
  en={"hero": {"head": ["Royal Bedding Set", "Hotel Style"], "sub": ["100% cotton, plain or satin stripe white", "for king beds 180x200 cm"]},
      "uses": {"title": "Hotel Details", "labels": ["Striped Duvet Cover", "Plain Cotton", "Fitted Sheet", "Mattress Protector"]},
      "feat": {"type": "list", "title": "Three Set Levels", "feats": [["Basic", "Duvet cover, sheet, 2 pillowcases"], ["Plus", "Basic + insert + protector"], ["Royal", "Plus + 2 pillows"], ["Sizes", "Duvet 240x260, sheet 180x200x35"]]}}, panel=True)

FAM['firecube'] = dict(sku='HB-FIRECUBE-5', hero=(a3('HB-FIRECUBE-5', 2), ['مكعبات الإشعال', 'للشوي والتخييم'], ['12 مكعب في كل علبة', 'لإشعال الفحم والحطب بسهولة']),
  uses=('لكل جلسة نار', [(a3('HB-FIRECUBE-5', 2), 'رحلات البر'), (a3('HB-FIRECUBE-5', 3), 'المدفأة'), (a3('HB-FIRECUBE-5', 4), 'شواية الفحم'), (a3('HB-FIRECUBE-5', 5), '12 مكعب بالعلبة')]),
  feat=(a3('HB-FIRECUBE-5', 1), 'طريقة الاستخدام', [('ضع مكعبا أو اثنين', 'تحت الفحم أو الحطب'), ('أشعل المكعبات', 'ثم أضف الوقود تدريجيا'), ('سريعة الاشتعال', 'تحفظ بعيدا عن الأطفال'), ('لا تتركها دون مراقبة', 'راقب النار دائما')]),
  alt=['مكعبات الإشعال من HABBAA لإشعال الفحم والحطب', 'استخدامات مكعبات الإشعال من HABBAA في الرحلات والمدفأة والشوي', 'طريقة استخدام مكعبات الإشعال من HABBAA وتعليمات السلامة'],
  en={"hero": {"head": ["BBQ Lighting Cubes", "for Grills and Camping"], "sub": ["12 cubes in every box", "to light charcoal and wood easily"]},
      "uses": {"title": "For Every Fire", "labels": ["Desert Trips", "Fireplace", "Charcoal Grill", "12 Cubes per Box"]},
      "feat": {"type": "list", "title": "How to Use", "feats": [["Place 1 or 2 cubes", "Under charcoal or wood"], ["Light the cubes", "Then add fuel gradually"], ["Highly flammable", "Keep away from children"], ["Never unattended", "Always watch the fire"]]}}, panel=True)

BLOCK = ['جماع', 'مص', 'كس', 'لعن', 'بز', 'ثدي', 'علق', 'هور', 'جن', 'نيك', 'لسبو', 'فوهة']
def texts(c):
    t = c['hero'][1] + c['hero'][2] + [c['uses'][0]] + [l for _, l in c['uses'][1]] + [c['feat'][1]]
    for x, y in c['feat'][2]: t += [x, y]
    return t + c['alt']
bad = [(k, b, t) for k, c in FAM.items() for t in texts(c) for b in BLOCK if b in re.sub(r'[\sً-ْ]', '', t)]
bad += [(k, b, ' '.join(texts(c))) for k, c in FAM.items() for b in BLOCK if b in re.sub(r'[\sً-ْ]', '', ' '.join(c['hero'][1] + c['hero'][2]))]
if bad: print('BLOCKED', bad); sys.exit(1)
from PIL import Image, ImageFilter, ImageDraw
def widesrc(p, k):
    im = Image.open(p).convert('RGB'); W, H = 1464, 600
    bg = im.resize((W, int(im.height * W / im.width))).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(30))
    sq = im.resize((H, H), Image.LANCZOS)
    m = Image.new('L', (H, H), 255); d = ImageDraw.Draw(m)
    for i in range(60): d.line([(H - 60 + i, 0), (H - 60 + i, H)], fill=int(255 * (1 - i / 60)))
    bg.paste(sq, (40, 0), m)
    out = f'/tmp/wide_{k}.jpg'; bg.save(out, quality=95); return out
if __name__ == '__main__':
    for k in sys.argv[1:] or list(FAM):
        c = FAM[k]
        if not os.path.exists(c['feat'][0]): print('skip', k); continue
        L.hero(widesrc(c['hero'][0], k), c['hero'][1], c['hero'][2], O + f'{k}-1-hero', panel=c['panel'])
        L.uses(c['uses'][1], c['uses'][0], O + f'{k}-2-uses')
        L.features(c['feat'][0], c['feat'][1], c['feat'][2], O + f'{k}-3-feat', photo='pad')
        json.dump(c['en'], open(f'/home/claude/habbaa-product-images/pipeline/pro/en_copy/v2/{k}.json', 'w'), ensure_ascii=False)
        print('done', k)
