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
('p','biomech-physio-karukachal','Biomech Physiotherapy Clinic','Biomech Physio','Karukachal',5.0,35,'085939 19616','918593919616','Karukachal',[510,960]),
('p','vell-care-physio-changanassery','Vell Care Physiotherapy Clinic','Vell Care Physio','Changanassery',4.8,44,'096451 84250','919645184250','Kurishumoodu, Changanassery',[570,1140]),
('p','green-spring-physio-changanassery','Green Spring Physiotherapy Clinic and Rehabilitation Home','Green Spring Physio','Changanassery',5.0,118,'098954 93362','919895493362','Vattappally, Changanassery',[600,1200]),
('p','alphonsa-physio-nedumkunnam','Alphonsa Physiotherapy Centre And Sports Clinic','Alphonsa Physio','Nedumkunnam',5.0,102,'085903 88815','918590388815','Karukachal Manimala Road, Nedumkunnam',[600,1140]),
('o','edge-opticals-changanassery','Edimannickal EDGE Opticals','EDGE Opticals','Changanassery',4.9,523,'090722 81777','919072281777','Bypass Road, Puzhavathu, Changanassery',[570,1170]),
('o','kr-optics-thengana','KR Optics','KR Optics','Thengana',5.0,52,'085901 24676','918590124676','Changanassery Vazhoor Road, Thengana',[510,1230]),
('o','leela-optic-plus-nedumkunnam','Leela Optic Plus','Leela Optic Plus','Nedumkunnam',4.9,47,'097784 58274','919778458274','Karukachal Manimala Road, Nedumkunnam',[540,1200]),
('d','dentolight-karukachal','Dentolight Multispeciality General & Laser Dental Clinic','Dentolight Dental','Karukachal',5.0,359,'097472 83039','919747283039','Changanassery Vazhoor Road, Karukachal',[540,1080]),
('s','grace-beauty-parlour-karukachal','Grace Beauty Parlour','Grace Beauty','Karukachal',4.9,53,'098479 99677','919847999677','Near Police Station, Karukachal',[540,1080]),
('s','royal-touch-beauty-veroor','Royal Touch Beauty Parlour','Royal Touch Beauty','Veroor',4.8,148,'080899 63904','918089963904','Changanassery Vazhoor Road, Veroor',[540,1230]),
('s','princes-queen-salon-changanassery','Princes Queen Unisex Salon',"Princes Queen Salon",'Changanassery',4.9,36,'085909 68249','918590968249','Kurishumoodu Junction, Changanassery',[600,1140]),
]
out=[]
for k,slug,name,short,area,r,n,ph,wa,addr,hrs in rows:
    d=mk(BASE[k],slug,name,short,area,r,n,ph,wa,addr,name+' '+area,hrs,PR[k],lead(k,addr,n,area),H[k]%area)
    if k=='d': d=dn(d)
    out.append(d)
open('chg_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
