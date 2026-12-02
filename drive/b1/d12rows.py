import json
exec(open('d12content.py').read().split("BAN = [")[0])
NODE={'UTILITY_KNIFE':'17020297031','CUTTING_BOARD':'51684661031','BLADED_FOOD_PEELER':'16889035031','FOOD_GRATER':'27054056031',
'FOOD_STRAINER':'16856564031','SPOON':'30434352031','SKEWER':'16973326031','BAKING_PAN':'16856885031','SOAP_DISH':'16856638031',
'TOILET_SEAT':'16620905031','CLEANING_BRUSH':'28235368031','BATHING_SPONGE':'85456847031','PICTURE_FRAME':'16856739031',
'BOOK_DOCUMENT_STAND':'51684792031','COAT':'90137184031','CANDLE':'17033262031'}
PT={'KITCHEN_TOOL':'BLADED_FOOD_PEELER','GRATER':'FOOD_GRATER','STRAINER':'FOOD_STRAINER','TOILET_SEAT_COVER':'TOILET_SEAT','TOILET_BRUSH':'CLEANING_BRUSH',
'PLUNGER':'CLEANING_BRUSH','BATH_SPONGE':'BATHING_SPONGE','BOOK_STAND':'BOOK_DOCUMENT_STAND','RAIN_COAT':'COAT','HAIR_CUTTING_SCISSORS':'SCISSORS'}
OVR={'HB-D12-HONEYDIP6':'SPOON','HB-D12-GRATERKNIFE2':'FOOD_GRATER','HB-D12-KITSET6-PNK':'CUTTING_BOARD','HB-D12-SERVE3':'CUTTING_BOARD','HB-D12-MINIBOARD3-PNK':'CUTTING_BOARD'}
KN={'HB-D12-PARING6':'16888868031','HB-D12-TABLEKNIFE12-RED':'16889047031','HB-D12-KNIFESET5':'16888864031','HB-D12-KITSCISSORS':'16856551031','HB-D12-HAIRSCISSORS3':'16630580031'}
NPC={'CUTTER9-12':12,'CUTTER18-12':12,'KITSET6':6,'PARING6':6,'TABLEKNIFE12':12,'MINIBOARD3':3,'PEELOPEN2':2,'GRATERKNIFE2':2,'CRINKLE2':2,'PARINGSET3':3,'STRAINER4':4,'HONEYDIP6':6,'SKEWER200':200,'SERVE3':3,'KNIFESET5':5,'YPEELER6':6,'HAIRSCISSORS3':3,'SOAPBOX3':3,'SEATCOVER40':40,'BATHPUFF3':3,'6':6}
U='https://raw.githubusercontent.com/beljumlahGithub/habbaa-product-images/main/drive/b1/ai/'
rows=[]
for sku,v in D.items():
    pt=OVR.get(sku) or PT.get(v['pt'],v['pt'])
    node=KN.get(sku) or NODE[pt]
    n=1
    for k,c in NPC.items():
        if k in sku: n=c
    if 'CANDLE' in sku: n=6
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
    rows.append(r)
json.dump(rows,open('d12rows.json','w'),ensure_ascii=False)
print(len(rows), sorted(set(r['product_type'] for r in rows)))
