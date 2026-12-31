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
('d','quality-dental-spa-kaipattoor','Quality Dental Spa','Quality Dental Spa','Kaipattoor',4.9,386,'094472 78212','919447278212','Church Road, Kaipattoor',[570,1140]),
('d','dr-aryas-smile-care-pandalam',"Dr Aryas Smile & Care Dental Clinic","Dr Aryas Smile",'Pandalam',4.9,70,'089435 21054','918943521054','Kurampala, Pandalam',[570,1110]),
('d','denzdent-pandalam','Denzdent Super Speciality Dental Avenue','Denzdent','Pandalam',4.9,110,'089217 60667','918921760667','Bison Building, Kulanada Omalloor Road, Pandalam',[570,1140]),
('o','grace-optical-mallappally','Grace Optical','Grace Optical','Mallappally',4.9,131,'080754 86083','918075486083','Mallappally',[570,1230]),
('o','varghese-opticals-thiruvalla','Varghese Opticals','Varghese Opticals','Thiruvalla',5.0,139,'094969 51424','919496951424','MC Road, Thiruvalla',[570,1230]),
('o','eyewink-optical-ranni','Eyewink Optical Store','Eyewink Optical','Ranni',5.0,181,'088911 37622','918891137622','Pazhavangadi, Ranni',[570,1230]),
('o','olive-opticals-ranni','Olive Opticals','Olive Opticals','Ranni',5.0,186,'079075 92329','917907592329','opposite Private Bus Stand, Ranni',[570,1230]),
('s','pink-beauty-parlour-thiruvalla','Pink Beauty Parlour','Pink Beauty','Thiruvalla',5.0,160,'098463 71199','919846371199','Nedumpuram, Thiruvalla',[600,1170]),
('s','zayanas-salon-thiruvalla','Zayanas Unisex Salon & Academy','Zayanas Salon','Thiruvalla',4.6,163,'090729 11165','919072911165','Kizhakken Muthoor, Thiruvalla',[600,1200]),
('s','venicia-beauty-thiruvalla','Venicia Unisex Beauty Salon and Makeup Studio','Venicia Beauty','Thiruvalla',4.6,159,'096565 64999','919656564999','MG Road, Thiruvalla',[600,1200]),
('s','olivia-beauty-parlour-aranmula','Olivia Beauty Parlour','Olivia Beauty','Aranmula',4.8,279,'089218 48085','918921848085','Aranmula Pandalam Road, Edayaranmula',[600,1170]),
('s','bethsheba-makeup-mallappally','Bethsheba Makeup Studio','Bethsheba Makeup','Mallappally',4.9,766,'088481 53139','918848153139','Parel Plaza, Mallappally',[600,1200]),
('p','move-better-physio-enathu','Move Better Physiotherapy Clinic and Rehab','Move Better Physio','Enathu',5.0,32,'094470 75781','919447075781','Kottarakkara Mannady Road, Enathu',[570,1110]),
]
out=[]
for k,slug,name,short,area,r,n,ph,wa,addr,hrs in rows:
    d=mk(BASE[k],slug,name,short,area,r,n,ph,wa,addr,name+' '+area,hrs,PR[k],lead(k,addr,n,area),H[k]%area)
    if k=='d': d=dn(d)
    out.append(d)
open('pta_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
