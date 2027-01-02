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
('o','darsana-opticals-perumbavoor','Darsana Opticals (since 1980)','Darsana Opticals','Perumbavoor',5.0,110,'099612 23544','919961223544','AM Road, Govt Hospital Junction, Perumbavoor',[540,1200]),
('o','eyediya-opticals-perumbavoor','Eyediya Opticals','Eyediya Opticals','Perumbavoor',5.0,104,'089212 82559','918921282559','SH 1, near Federal Bank, Perumbavoor',[600,1140]),
('o','lens-world-opticals-perumbavoor','Lens World Opticals','Lens World Opticals','Perumbavoor',4.9,80,'070128 69822','917012869822','AM Road, near Village Office, Perumbavoor',[540,1230]),
('o','kurians-opticals-perumbavoor','Kurians Opticals','Kurians Opticals','Perumbavoor',4.8,132,'081118 82965','918111882965','Perumbavoor Puthencruz Road, Perumbavoor',[570,1170]),
('o','enjakudy-eye-perumbavoor','Enjakudy Eye Hospital & Spex Factory','Enjakudy Eye','Perumbavoor',4.9,409,'062826 76909','916282676909','PP Road, Perumbavoor Puthencruz Road, Perumbavoor',[570,1230]),
('d','madathil-kidsdent-perumbavoor','Dr Henry and Dr. Elza Madathil KIDSDENT','Madathil KIDSDENT','Perumbavoor',4.9,305,'082810 76564','918281076564','Private Bus Stand Road, Perumbavoor',[570,1110]),
('d','madathil-dental-perumbavoor','Madathil Dental Clinic','Madathil Dental','Perumbavoor',4.7,151,'097442 83214','919744283214','Private Bus Stand Road, Perumbavoor',[480,1320]),
('d','kripa-dental-perumbavoor','Kripa Multispeciality Dental Centre','Kripa Dental','Perumbavoor',5.0,38,'079074 51028','917907451028','SH 1, opp. ESAF Bank, Perumbavoor',[570,1080]),
('s','soho-beauty-garden-perumbavoor','Soho Beauty Garden','Soho Beauty Garden','Perumbavoor',4.8,300,'089215 61515','918921561515','Perumbavoor Town',[570,1230]),
('s','yamee-beauty-perumbavoor','Yamee Beauty Salon','Yamee Beauty','Perumbavoor',4.8,93,'085907 47629','918590747629','AM Thomas Road, Pallimukku, Perumbavoor',[600,1110]),
('s','d-salon-perumbavoor','D Salon Perumbavoor','D Salon','Perumbavoor',4.9,207,'097784 60928','919778460928','Onnammile Bus Stop, Perumbavoor',[570,1260]),
('s','melvins-shahnaz-perumbavoor','Melvins Shahnaz Herbal Beauty Care','Melvins Beauty Care','Perumbavoor',4.8,71,'094471 82070','919447182070','Perumbavoor Town',[600,1080]),
('s','mollys-shangreela-perumbavoor','Mollys Shangreela Salon and Makeup Studio','Mollys Shangreela','Perumbavoor',4.6,204,'098461 25850','919846125850','Opp. Government Boys HSS, Perumbavoor',[570,1170]),
]
out=[]
for k,slug,name,short,area,r,n,ph,wa,addr,hrs in rows:
    d=mk(BASE[k],slug,name,short,area,r,n,ph,wa,addr,name+' '+area,hrs,PR[k],lead(k,addr,n,area),H[k]%area)
    if k=='d': d=dn(d)
    out.append(d)
open('prv_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
