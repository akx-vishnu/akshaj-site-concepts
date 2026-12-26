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
('dr-swethas-dental-kannur',DENT,"Dr Swetha's Pro Dental Care",'Dr Swetha','Payyambalam',5.0,'61','070124 55146','Dental care at SN Park Road, Payyambalam, Kannur.','SN Park Rd, Payyambalam, Kannur',hrs(570,1110)),
('dentistar-dental-kannur',DENT,"Dr. Twinkle's DentiStar Family Dental Clinic",'DentiStar','South Bazar',4.8,'138','099618 51900','Family dental care at Kakkad Road, South Bazar, Kannur.','Kakkad Rd, South Bazar, Puzhathi Housing Colony, Kannur',hrs(570,1140)),
('cosmodent-kannur',DENT,'Dr. Shahida Cosmodent Clinic','Cosmodent','Thavakkara',5.0,'140','085902 52883','Dental and cosmetic dentistry at Thayatheru, Thavakkara, Kannur.','Thayatheru - Thavakkara Rd, near Malayala Manorama, Kannur',hrs(570,1080)),
('vr-physio-kannur',PHY,'VR Medical Centre','VR Medical Centre','Fort Road',4.6,'266','080783 33444','Physiotherapy care at Emad Tower, Fort Road, Kannur.','Ground Floor, Emad Tower, Fort Rd, Kannur',hrs(420,1140)),
('dunes-beauty-kannur',SAL,'Dunes Beauty Parlour','Dunes','Kannur',4.7,'382','098952 88273','Beauty parlour and bridal makeup in Kannur.','Kannur',hrs(570,1260,7)),
('soundarya-beauty-kannur',SAL,'Soundarya Beauty World','Soundarya','Parakkandy',4.8,'167','098470 03376','Beauty and bridal services at KP Plaza, Parakkandy, Kannur.','1st floor, KP Plaza, Parakkandy - Manjappalam Rd, Kannur',hrs(540,1080,6,(540,840))),
('glitz-beauty-kannur',SAL,'Glitz Beauty Clinic','Glitz','Fort Road',4.7,'152','090482 33639','Beauty and groom makeup at Fort Light Complex, Fort Road, Kannur.','1st floor, Fort Light Complex, Fort Rd, Kannur',hrs(600,1230,7)),
('fobs-beauty-kannur',SAL,'Fobs Beauty Clinic','Fobs','Prabhath Junction',4.8,'86','097462 86893','Beauty care at Prabhath Complex, Prabhath Junction, Kannur.','Prabhath Complex, Prabhath Junction, Kannur',hrs(600,1320,6,(660,900))),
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
open('kannur_configs.txt','w',encoding='utf-8').write(',\n'.join(out)+'\n')
print(len(out))
