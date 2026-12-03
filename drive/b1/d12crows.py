import json
exec(open('d12ccontent.py').read().split("BAN = [")[0])
NODE={'UTILITY_KNIFE':'17020297031','CUTTING_BOARD':'51684661031','BLADED_FOOD_PEELER':'16889035031','FOOD_GRATER':'27054056031',
'FOOD_STRAINER':'16856564031','SPOON':'30434352031','SKEWER':'16973326031','BAKING_PAN':'16856885031','SOAP_DISH':'16856638031',
'TOILET_SEAT':'16620905031','CLEANING_BRUSH':'28235368031','BATHING_SPONGE':'85456847031','PICTURE_FRAME':'16856739031',
'BOOK_DOCUMENT_STAND':'51684792031','COAT':'90137184031','CANDLE':'17033262031','FORK':'30434355031','DRINKING_CUP':'16889099031','WHISK_UTENSIL':'16856573031','TOWEL':'16630586031','CAKE_TOPPER':'22936588031','UTILITY_SPONGE':'51684496031','DISHWARE_PLATE':'50146599031','SCREWDRIVER':'16620994031','HOME_FURNITURE_AND_DECOR':'16856178031','BROOM':'51684505031','CLOTHES_PIN':'16856228031','DRINKING_STRAW':'16888759031','BAKING_PAPER':'16856901031'}
PT={'KITCHEN_TOOL':'BLADED_FOOD_PEELER','GRATER':'FOOD_GRATER','STRAINER':'FOOD_STRAINER','TOILET_SEAT_COVER':'TOILET_SEAT','TOILET_BRUSH':'CLEANING_BRUSH',
'PLUNGER':'CLEANING_BRUSH','BATH_SPONGE':'BATHING_SPONGE','BOOK_STAND':'BOOK_DOCUMENT_STAND','RAIN_COAT':'COAT','HAIR_CUTTING_SCISSORS':'SCISSORS','WHISK':'WHISK_UTENSIL','SPONGE':'UTILITY_SPONGE','PLATE':'DISHWARE_PLATE','PARCHMENT_PAPER':'BAKING_PAPER','CLOTHESPIN':'CLOTHES_PIN'}
OVR={'HB-D12-KITSET6-GRN':'CUTTING_BOARD','HB-D12-MINIBOARD3-GRN':'CUTTING_BOARD','HB-D12-HONEYDIP6':'SPOON','HB-D12-GRATERKNIFE2':'FOOD_GRATER','HB-D12-KITSET6-PNK':'CUTTING_BOARD','HB-D12-SERVE3':'CUTTING_BOARD','HB-D12-MINIBOARD3-PNK':'CUTTING_BOARD'}
KN={'HB-D12-IHRAM':'16856626031','HB-D12-TABLEKNIFE12-GRY':'16889047031','HB-D12-TABLEKNIFE12-GRN':'16889047031','HB-D12-SCISSORS12':'16856551031','HB-D12-CAKEPLATE-PNK':'16889124031','HB-D12-PARING6':'16888868031','HB-D12-TABLEKNIFE12-RED':'16889047031','HB-D12-KNIFESET5':'16888864031','HB-D12-KITSCISSORS':'16856551031','HB-D12-HAIRSCISSORS3':'16630580031'}
NPC={'CUTTER9-12':12,'CUTTER18-12':12,'KITSET6':6,'PARING6':6,'TABLEKNIFE12':12,'MINIBOARD3':3,'PEELOPEN2':2,'GRATERKNIFE2':2,'CRINKLE2':2,'PARINGSET3':3,'STRAINER4':4,'HONEYDIP6':6,'SKEWER200':200,'SERVE3':3,'KNIFESET5':5,'YPEELER6':6,'HAIRSCISSORS3':3,'SOAPBOX3':3,'SEATCOVER40':40,'BATHPUFF3':3}
U='https://raw.githubusercontent.com/beljumlahGithub/habbaa-product-images/main/drive/b1/ai/'
rows=[]
for sku,v in D.items():
    if 'PONCHO' in sku: continue
    pt=OVR.get(sku) or PT.get(v['pt'],v['pt'])
    node=KN.get(sku) or NODE[pt]
    n=v['n']
    L,W,H=v['dims']
    desc=v['ar_title'].split('HABBAA ',1)[1]+'. '+' '.join(b.split(':',1)[1].strip() for b in v['ar_b'])
    r={'contribution_sku':sku,'product_type':pt,'::record_action':'إنشاء أو استبدال (تحديث كامل)','item_name':v['ar_title'],'brand':'HABBAA',
       'amzn1.volt.ca.product_id_type':'معفٍ من رقم GTIN','recommended_browse_nodes':node,'manufacturer':'HABBAA','model_number':sku,'model_name':sku,'part_number':sku,
       'product_description':desc,'generic_keyword':v['ar_kw'],'color':v['color'],'material':v['mat'],'number_of_items':n,'item_package_quantity':1,'number_of_pieces':n,
       'unit_count':n,'unit_count#1.type.value':'العد','included_components':v['pack'][0],'condition_type':'جديد',
       'fulfillment_availability#1.fulfillment_channel_code':'خدمة الشحن من Amazon (الاتحاد الأوروبي)',
       'purchasable_offer[audience=ALL]#1.our_price#1.schedule#1.value_with_tax':v['price'],'list_price#1.value_with_tax':v['price'],'list_price#1.currency':'SAR',
       'country_of_origin':'الصين','batteries_required':'لا','supplier_declared_dg_hz_regulation':'غير قابل للتطبيق',
       'item_weight':v['wt'],'item_weight#1.unit':'كيلوجرامات','item_package_weight':round(v['wt']+0.05,2),'item_package_weight#1.unit':'كيلوجرامات'}
    for i,b in enumerate(v['ar_b']): r['bullet_point' if i==0 else f'bullet_point#{i+1}.value']=b
    r['main_product_image_locator#1.media_location']=U+sku+'_1.jpg'
    for i in range(1,8): r[f'other_product_image_locator_{i}#1.media_location']=U+sku+f'_{i+1}.jpg'
    for pre,dd in (('item_package_dimensions',(L+1,W+1,H+1)),('item_dimensions',(L,W,H))):
        for ax,val in zip(('length','width','height'),dd):
            r[f'{pre}#1.{ax}.value']=val; r[f'{pre}#1.{ax}.unit']='سنتيمترات'
    CM='سنتيمترات'
    def setdims(pre,axes,vals):
        for ax,val in zip(axes,vals): r[f'{pre}#1.{ax}.value']=val; r[f'{pre}#1.{ax}.unit']=CM
    r['number_of_boxes']=1
    if pt in ('CUTTING_BOARD','KITCHEN_KNIFE','BLADED_FOOD_PEELER','FOOD_GRATER','FOOD_STRAINER','SPOON','BAKING_PAN','COAT'): r['care_instructions']='غسيل يدوي فقط'
    if pt=='UTILITY_KNIFE': r['power_source_type']='hand_powered'
    if pt=='CUTTING_BOARD': setdims('item_length_width_thickness',('length','width','thickness'),(L,W,H))
    if pt=='KITCHEN_KNIFE': r['item_length']=L; r['item_length#1.unit']=CM
    if pt in ('FOOD_STRAINER','CLEANING_BRUSH'): setdims('item_length_width_height',('length','width','height'),(L,W,H))
    if pt in ('SPOON','CANDLE'): r['power_plug_type']='بدون قابس'
    if pt=='CANDLE': r['accepted_voltage_frequency']='من 220 إلى 240 فولت و60 هرتز'; setdims('item_width_height',('width','height'),(W,L))
    if pt in ('BAKING_PAN','BOOK_DOCUMENT_STAND'): setdims('item_depth_width_height',('depth','width','height'),(W,L,H))
    if pt in ('SOAP_DISH','TOILET_SEAT','PICTURE_FRAME'): setdims('item_length_width',('length','width'),(L,W))
    if pt=='SOAP_DISH': r['fabric_type']='بلاستيك'
    if pt=='BOOK_DOCUMENT_STAND': r['warranty_description']='لا يوجد ضمان'
    if pt=='COAT':
        kid='KID' in sku
        r.update({'fabric_type':'فينيل','style':'معطف بانشو','department':'للأطفال من الجنسين' if kid else 'للكبار من الجنسين','target_gender':'للجنسين',
          'age_range_description':'طفل' if kid else 'بالغ','apparel_size#1.size':'مقاس واحد','apparel_size#1.size_class':'Alpha','apparel_size#1.size_system':'UAE/KSA',
          'apparel_size#1.body_type':'منتظم','apparel_size#1.height_type':'منتظم','weave_type':'مستو','closure#1.type':'سحب','outer#1.material':'فينيل'})
    if pt in ('WHISK_UTENSIL','FORK','DRINKING_STRAW','BAKING_PAPER'): r['care_instructions']='غسيل يدوي'
    if pt=='BAKING_PAPER': r['item_form']='ورقة'
    if pt=='DRINKING_CUP':
        r['care_instructions']='غسيل يدوي فقط'; r['capacity']=100; r['capacity#1.unit']='مليلترات'
    if pt in ('DRINKING_CUP','CAKE_TOPPER'): setdims('item_width_height',('width','height'),(W,L))
    if pt=='DISHWARE_PLATE':
        r['pattern']='سادة'; r['is_fragile']='لا'; r['number_of_sets']=1; setdims('item_length_width_thickness',('length','width','thickness'),(L,W,H))
    if pt=='CAKE_TOPPER':
        r.update({'target_audience_keyword':'للكبار من الجنسين','occasion_type':'التخرج','contains_food_or_beverage':'لا','warranty_description':'لا يوجد ضمان',
                  'safety_warning':'للزينة فقط، لا يؤكل','eu_toys_safety_directive_age_warning':'لا يوجد تحذير ينطبق','eu_toys_safety_directive_warning':'لا يوجد تحذير ينطبق'})
    if pt in ('SCREWDRIVER','HOME_FURNITURE_AND_DECOR'):
        r['power_plug_type']='بدون قابس'; r['accepted_voltage_frequency']='من 220 إلى 240 فولت و60 هرتز'
    if pt=='SCREWDRIVER': r['head#1.style']='فيليبس'
    if pt=='HOME_FURNITURE_AND_DECOR': r['is_assembly_required']='لا'
    if pt=='TOWEL': r['fabric_type']='مايكروفايبر'; setdims('item_length_width',('length','width'),(L,W))
    rows.append(r)
OLD={'UTILITY_KNIFE','CUTTING_BOARD','BLADED_FOOD_PEELER','FOOD_GRATER','FOOD_STRAINER','SPOON','SKEWER','BAKING_PAN','SOAP_DISH','TOILET_SEAT','CLEANING_BRUSH','BATHING_SPONGE','PICTURE_FRAME','BOOK_DOCUMENT_STAND','COAT','CANDLE','KITCHEN_KNIFE','SCISSORS'}
json.dump([r for r in rows if r['product_type'] in OLD],open('d12c_old.json','w'),ensure_ascii=False)
json.dump([r for r in rows if r['product_type'] not in OLD],open('d12c_new.json','w'),ensure_ascii=False)
print(len(rows), sorted(set(r['product_type'] for r in rows)))
