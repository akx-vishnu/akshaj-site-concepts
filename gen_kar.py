import ast,copy,re
src=open('build_demos.py',encoding='utf-8').read()
st=src.index('BUSINESSES = [');
lines=src[st:].split('\n')
B={}
for ln in lines:
    t=ln.strip().rstrip(',')
    if t.startswith("{'slug'"):
        try:
            d=ast.literal_eval(t); B[d['slug']]=d
        except Exception: pass
sal=B['pearl-salon-chengannur'];phy=B['dwaraka-rehabs-mavelikara'];opt=B['kurians-opticals-mavelikara'];den=B['d-care-dental-cherthala']
def mk(base,slug,name,short,area,rating,rn,phone,wa,addr,mapq,hrs,problem,lead,h1,color=None):
    s=repr(base)
    old=dict(name=base['name'],short=base['short'],area=base['area'],addr=base['address'],mapq=base['map_q'],phone=base['phone'],wa=base['wa_num'],slug=base['slug'])
    for k,v in [('name',name),('short',short),('area',area),('addr',addr),('mapq',mapq),('phone',phone),('wa',wa),('slug',slug)]:
        s=s.replace(old[k],v)
    d=ast.literal_eval(s)
    d['mark']=short[0]; d['person']['initials']=short[0]
    d['rating']=rating; d['reviews_n']=str(rn)
    d['facts']=[(f'{rating} ★','on Google'),(str(rn),'Google reviews'),(area,'visit us')]
    d['why'][0]=(f'{rating} on Google',f'From {rn} reviews.')
    d['hours']={x:[hrs] for x in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']}
    d['lead']=lead; d['h1']=h1; d['fix']['problem']=problem
    d['logo_sub']=d['logo_sub'].rsplit('·',1)[0]+'· '+area
    d['logo']=short; d['person']['name']='Visit '+short
    return d

SP="new customers keep messaging to ask which services you offer and when a slot is free."
PP="new patients don't know if you treat their problem, and calls go unanswered during sessions."
OP="eye test enquiries become calls, and walk-ins wait when the optometrist is busy."
DP="patients phone again and again to ask if a slot is free, and calls go unanswered while you are treating."
def dn(d):
    d['fix']['eyebrow']='Fix: no more phone queue'; d['fix']['h2']='See free slots and book at '+d['short']+' in 20 seconds'
    d['fix']['sub']='Pick a treatment, day and time. WhatsApp opens with the request filled in, so the front desk only has to say yes.'
    return d
def lead(kind,place,n,area):
    if kind=='s': return f"Beauty salon at {place}. With {n} reviews, new customers keep messaging to ask which services you offer and when a slot is free."
    if kind=='p': return f"Physiotherapy at {place}. New patients do not know if you treat their problem, and calls go unanswered during sessions."
    if kind=='o': return f"Optical shop at {place}. With {n} reviews, eye test enquiries become calls, and walk-ins wait for the optometrist."
    return f"Dental care at {place}. Patients phone again and again to ask if a slot is free, and calls go unanswered while you are treating."
H={'s':'Check a free slot in seconds<br>in <span>%s</span>','p':'Book your session, skip the phone<br>in <span>%s</span>','o':'Eye test slots, no waiting<br>in <span>%s</span>','d':'Book your dental visit,<br>skip the call in <span>%s</span>'}
BASE={'s':sal,'p':phy,'o':opt,'d':den}; PR={'s':SP,'p':PP,'o':OP,'d':DP}
rows=[
('p','re-life-physio-karunagappally','Re-Life Physiotherapy Clinic and Wellness Centre','Re-Life Physio','Karunagappally',5.0,177,'090617 30979','919061730979','Karunagappally',[570,1110]),
('d','we-care-dental-kozhimukku','We Care Multi Speciality Dental Care','We Care Dental','Kozhimukku',5.0,47,'099619 82024','919961982024','Vallikkavu-Oachira Road, Kozhimukku, Karunagappally',[570,1140]),
('d','sree-sarada-dental-changankulangara','Sree Sarada Dental & Ayurvedic Centre','Sree Sarada Dental','Changankulangara',5.0,63,'079071 26258','917907126258','Block Junction, Changankulangara',[570,1080]),
('d','dent-roots-karunagappally','Dent Roots Multispeciality Dental Hub','Dent Roots','Karunagappally',4.9,106,'095392 40226','919539240226','KMP Building, Karunagappally',[570,1110]),
('s','zera-makeover-prayar','Zera Makeover','Zera Makeover','Prayar',5.0,88,'081578 36332','918157836332','Idayanambalam, Prayar North',[600,1080]),
('s','dakshas-makeover-oachira','Dakshas Makeover & Family Salon','Dakshas Makeover','Oachira',4.9,42,'094006 95606','919400695606','opposite SBI, Oachira',[600,1200]),
('o','meenakshy-vision-care-haripad','Meenakshy Vision Care','Meenakshy Vision','Haripad',4.9,323,'096450 11222','919645011222','North of Town Hall Junction, Haripad',[570,1260]),
('o','4eyes-hi-tech-opticals-haripad','4Eyes Hi-Tech Opticals','4Eyes Opticals','Haripad',4.9,686,'081119 49618','918111949618','Ezhikkakath Junction, Haripad',[570,1260]),
('s','salon-meesai-haripad','Salon Meesai Mens Grooming','Salon Meesai','Haripad',4.9,135,'079026 46425','917902646425','Town Hall Junction, Haripad',[600,1200]),
('s','rafeeka-azad-haripad','Rafeeka Azad Skin Hair Makeup & Academy','Rafeeka Azad','Haripad',4.9,247,'075598 08456','917559808456','near KSRTC, Haripad',[600,1170]),
('p','sgm-physio-haripad','SGM Physiotherapy Clinic','SGM Physio','Haripad',5.0,50,'075919 34373','917591934373','Haripad Town Road, Haripad',[540,1110]),
('d','ar-dental-hub-haripad','A R Dental Hub','A R Dental Hub','Haripad',4.9,41,'062354 07963','916235407963','Haripad Police Station Road, Haripad',[570,1140]),
('s','fair-look-beauty-haripad','Fair Look Beauty Parlour','Fair Look Beauty','Haripad',4.8,76,'095629 73648','919562973648','RK Junction, NH 66, Haripad',[600,1170]),
]
out=[]
for k,slug,name,short,area,r,n,ph,wa,addr,hrs in rows:
    d=mk(BASE[k],slug,name,short,area,r,n,ph,wa,addr,name+' '+area,hrs,PR[k],lead(k,addr,n,area),H[k]%area)
    if k=='d': d=dn(d)
    out.append(d)
open('kar_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
