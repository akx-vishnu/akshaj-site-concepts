import pprint
D=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def hrs(o,c,days=6,sun=None):
    h={d:[[o,c]] for d in D[:days]}
    if sun: h['Sunday']=[list(sun)]
    return h
DENT=dict(category='Dental clinic',color='#1d4ed8',color_dk='#1e40af',tint='#e8effd',tint2='#c9d8f9',art='tooth',cta='Book on WhatsApp',wa_text="I'd like to book an appointment.",svc_nav='Treatments',svc_h2='Complete dental care',
 services=[('clean','Cleaning & Polishing','Healthy gums and a fresh smile.'),('tooth','Fillings','Tooth-coloured restorations.'),('shield','Root Canal','Save a painful tooth.'),('crown','Crowns & Bridges','Strong, natural-looking caps.'),('braces','Braces & Aligners','Straighter teeth for all ages.'),('implant','Implants','Replacement for missing teeth.'),('sparkle','Teeth Whitening','A brighter smile.'),('child','Kids\' Dentistry','Gentle care for children.')],
 options=['Cleaning & Polishing','Fillings','Root Canal','Crowns & Bridges','Braces & Aligners','Implants'],select_label='Treatment',h1pre='Care for your smile',tag='Dental clinic')
PHY=dict(category='Physiotherapy clinic',color='#047857',color_dk='#065f46',tint='#e4f6ee',tint2='#bfe8d6',art='steth',cta='Book on WhatsApp',wa_text="I'd like to book an appointment.",svc_nav='Treatments',svc_h2='Physiotherapy and rehab',
 services=[('leaf','Back & Neck Pain','Assessment and guided care.'),('shield','Joint Pain','Knee, shoulder and hip care.'),('sparkle','Sports Injuries','Get moving again safely.'),('clock','Post-surgery Rehab','Step-by-step recovery.'),('drop','Stroke Rehab','Regain strength and balance.'),('home','Posture Care','Sit and stand with ease.'),('child','Child Physiotherapy','Gentle, patient sessions.'),('leaf','Exercise Plans','Routines to follow at home.')],
 options=['Back & Neck Pain','Joint Pain','Sports Injuries','Post-surgery Rehab','Stroke Rehab','Posture Care'],select_label='Treatment',h1pre='Move better',tag='Physiotherapy clinic')
SAL=dict(category='Beauty parlour & bridal studio',color='#be185d',color_dk='#9d174d',tint='#fdeaf3',tint2='#f8cde1',art='lips',cta='Book on WhatsApp',wa_text="I'd like to check a date.",svc_nav='Services',svc_h2='Beauty and bridal services',
 services=[('sparkle','Bridal Makeup','Your wedding day look.'),('leaf','Hair Styling','Cuts, colour and styling.'),('drop','Facials','Glow and skin care.'),('sparkle','Party Makeup','For every occasion.'),('shield','Hair Treatments','Care for healthy hair.'),('clock','Threading & Waxing','Quick and clean.'),('leaf','Manicure & Pedicure','Hands and feet care.'),('home','Mehndi','Traditional designs.')],
 options=['Bridal Makeup','Hair Styling','Facials','Party Makeup','Hair Treatments','Threading & Waxing'],select_label='Service',h1pre='Your bridal look',tag='Beauty parlour & bridal studio')
L=[
('nahidas-blush-brew-kannur',SAL,"Nahida’s Blush&Brew",'Nahida’s','Thavakkara',4.9,'42','075609 96997','Beauty and bridal services above Meralda, Thavakkara, Kannur.','1st floor, above Meralda, Thavakkara, Kannur',hrs(630,1230,7)),
]
out=[]
for slug,T,name,short,area,r,n,ph,lead,addr,hours in L:
    c=dict(slug=slug,name=name,short=short,category=T['category'],area=area,mark=short[0],logo=short,logo_sub=f"{T['category']} \u00b7 {area}",
     color=T['color'],color_dk=T['color_dk'],tint=T['tint'],tint2=T['tint2'],art=T['art'],rating=r,reviews_n=n,phone=ph,cta=T['cta'],wa_text=T['wa_text'],
     h1=f"{T['h1pre']}<br>in <span>{area}</span>",lead=lead,facts=[(f"{r} \u2605",'on Google'),(n,'Google reviews'),(area,'visit us')],
     card_title='Book an appointment on WhatsApp',card_text='Send your preferred day and we will confirm on WhatsApp.',svc_nav=T['svc_nav'],svc_h2=T['svc_h2'],svc_sub='Sample list: edit to match.',services=T['services'],
     why_h2=f'Why people choose {short}',why=[(f'{r} on Google',f'From {n} reviews.'),('Easy to find',addr+'.'),('Book on WhatsApp','No app or login needed.'),('Clear timings','Hours listed on this page.')],
     person=dict(initials=short[0],name=f'Visit {short}',sub=area,quote='Message us on WhatsApp and we will help you plan your visit.',tag=T['tag']),
     reviews=['{Paste a Google review here}']*3,hours=hours,hours_ph=False,address=addr,map_q=f'{name} Kannur',book_eyebrow='Book an appointment',book_h2='Book an appointment on WhatsApp.',
     options=T['options'],select_label=T['select_label'],form_intro=f"Hi {short}, I'd like to enquire.",note_ph='Anything we should know (optional)',confirm=['Opening time and Sunday timings','Treatments offered','Photos','Real Google reviews'])
    out.append('    '+repr(c))
open('kannur2_configs.txt','w',encoding='utf-8').write(',\n'.join(out)+'\n')
print(len(out))
