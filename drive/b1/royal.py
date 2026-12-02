import json,re
TIERS={
 'BASIC':dict(ar='أساسي',en='Basic',price=354,fba=True,
   ar_c='كيس لحاف 240×260 سم، شرشف بمطاط 180×200×35 سم، 2 كيس مخدة 58×86 سم',
   en_c='Duvet cover 240x260 cm, fitted sheet 180x200x35 cm, 2 pillowcases 58x86 cm', n=4),
 'MID':dict(ar='وسط',en='Plus',price=649,fba=False,
   ar_c='كيس لحاف 240×260 سم، شرشف بمطاط 180×200×35 سم، 2 كيس مخدة 58×86 سم، حشوة لحاف، واقي مرتبة 180×200 سم',
   en_c='Duvet cover 240x260 cm, fitted sheet 180x200x35 cm, 2 pillowcases 58x86 cm, duvet insert, mattress protector 180x200 cm', n=6),
 'ROYAL':dict(ar='ملكي',en='Royal',price=999,fba=False,
   ar_c='كيس لحاف 240×260 سم، شرشف بمطاط 180×200×35 سم، 2 كيس مخدة 58×86 سم، حشوة لحاف، واقي مرتبة 180×200 سم، 2 مخدة',
   en_c='Duvet cover 240x260 cm, fitted sheet 180x200x35 cm, 2 pillowcases 58x86 cm, duvet insert, mattress protector 180x200 cm, 2 pillows', n=8),
}
STY={'PLN':dict(ar='أبيض سادة',en='Plain White',ard='سادة',end='plain'),'STR':dict(ar='أبيض مقلم',en='White Stripe',ard='مقلم',end='satin stripe')}
P={}
for t,v in TIERS.items():
  for s,w in STY.items():
    k=f'HB-ROYAL-{t}-{s}'
    ar_b=[f'محتويات الطقم ({v["n"]} قطع): {v["ar_c"]}.',
          f'قطن 100%: كيس لحاف 240×260 سم، 260 غرزة، باللون الأبيض {w["ard"]}.',
          'الشرشف بمطاط: 180×200 سم بجيب عمقه 35 سم يثبت على المرتبة.',
          'أكياس المخدات: 58×86 سم مع طية 15 سم تخفي المخدة.',
          'لسرير كينج: يناسب مرتبة 180×200 سم بطابع الفنادق الأبيض الأنيق.']
    en_b=[f'Set Contents ({v["n"]} pieces): {v["en_c"]}.',
          f'100% Cotton: Duvet cover 240x260 cm, 260 thread count, white {w["end"]}.',
          'Fitted Sheet: 180x200 cm with a 35 cm deep elastic pocket.',
          'Pillowcases: 58x86 cm with a 15 cm envelope flap.',
          'For King Beds: Fits 180x200 cm mattresses, classic white hotel style.']
    if t!='BASIC':
      ar_b[4]='واقي المرتبة: 180×200 سم باللون الأبيض، لسرير كينج 180×200 سم.'
      en_b[4]='Mattress Protector: 180x200 cm, white; for king beds 180x200 cm.'
    P[k]=dict(price=v['price'],fba=v['fba'],n=v['n'],tier_ar=v['ar'],tier_en=v['en'],col_ar=w['ar'],col_en=w['en'],
      ar_title=f'HABBAA الطقم الملكي مفارش فندقية قطن 100% بيضاء لسرير كينج 180×200، {v["ar"]} {v["n"]} قطع، كيس لحاف {w["ard"]} 240×260 وشرشف بمطاط وأكياس مخدات',
      en_title=f'HABBAA Royal 100% Cotton Hotel Bedding Set for King Bed 180x200, {v["en"]} {v["n"]} Pieces, White {w["end"].title()} Duvet Cover 240x260, Fitted Sheet and Pillowcases',
      ar_b=ar_b,en_b=en_b,
      ar_kw='طقم مفارش فندقي طقم لحاف كينج مفارش بيضاء شرشف بمطاط كيس لحاف كيس مخدة بياضات فندقية مفرش سرير كينج',
      en_kw='hotel bedding set king duvet cover set white bedding fitted sheet king pillowcases hotel sheets bed linen set')
bad=['مص','كس','لعن','بز','ثدي','علق','هور','جن','نيك','لسبو','فوهة','جماع']
for k,v in P.items():
  desc=v['ar_title']+' '+' '.join(b.split(':',1)[1] for b in v['ar_b'])+' '+v['ar_kw']
  t=re.sub(r'[ً-ْ\s]','',desc)
  for b in bad:
    if b in t: print('BAD',k,b)
json.dump(P,open('royal.json','w'),ensure_ascii=False)
print({k:(len(v['ar_title']),len(v['en_title'])) for k,v in P.items()})
