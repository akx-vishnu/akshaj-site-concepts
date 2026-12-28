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
sal=B['pearl-salon-chengannur'];phy=B['dwaraka-rehabs-mavelikara'];opt=B['kurians-opticals-mavelikara']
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
out=[
mk(sal,'leben-rouge-salon-oachira','Leben Rouge Salon','Leben Rouge Salon','Oachira',4.8,365,'077360 40804','917736040804','Premier Junction, Oachira','Leben Rouge Salon Oachira',[600,1200],SP,'Beauty salon at Premier Junction, Oachira. With 365 reviews, new customers keep messaging to ask which services you offer and when a slot is free.','Check a free slot in seconds<br>in <span>Oachira</span>'),
mk(sal,'evita-beauty-salon-krishnapuram','Evita Beauty Salon by Chithra','Evita Beauty Salon','Krishnapuram',5.0,59,'079947 76405','917994776405','Mukkada Junction, Krishnapuram, Kayamkulam','Evita Beauty Salon Krishnapuram',[570,1200],SP,'Beauty salon at Mukkada Junction, Krishnapuram. With 59 reviews, new customers keep messaging to ask which services you offer and when a slot is free.','Check a free slot in seconds<br>in <span>Krishnapuram</span>'),
mk(phy,'physio-homecare-kayamkulam','Physio Homecare Services','Physio Homecare','Kayamkulam',5.0,266,'089210 30554','918921030554','Kayamkulam','Physio Homecare Services Kayamkulam',[420,1170],PP,'Physiotherapy in Kayamkulam. With 266 reviews, new patients do not know if you treat their problem, and calls go unanswered during sessions.','Book your session, skip the phone<br>in <span>Kayamkulam</span>'),
mk(phy,'kovoor-physio-kayamkulam','Kovoor Physiotherapy Clinic','Kovoor Physio','Kayamkulam',4.9,95,'098475 91057','919847591057','Kunnathalumoodu, Kayamkulam','Kovoor Physiotherapy Clinic Kayamkulam',[600,1170],PP,'Physiotherapy clinic at Kunnathalumoodu, Kayamkulam. New patients do not know if you treat their problem, and calls go unanswered during sessions.','Book your session, skip the phone<br>in <span>Kayamkulam</span>'),
mk(phy,'cadence-physio-oachira','Cadence Physiotherapy and Sports Rehabilitation Centre','Cadence Physio','Oachira',5.0,85,'080734 44913','918073444913','Ochira Road, Oachira','Cadence Physiotherapy Oachira',[570,1170],PP,'Physiotherapy and sports rehab on Ochira Road, Oachira. New patients do not know if you treat their problem, and calls go unanswered during sessions.','Book your session, skip the phone<br>in <span>Oachira</span>'),
mk(phy,'medcare-physio-kayamkulam','Medcare Physiotherapy & Ayurvedic Centre','Medcare Physio','Kayamkulam',4.9,59,'090617 17025','919061717025','Kayamkulam','Medcare Physiotherapy Ayurvedic Centre Kayamkulam',[540,1200],PP,'Physiotherapy and Ayurvedic centre in Kayamkulam. New patients do not know if you treat their problem, and calls go unanswered during sessions.','Book your session, skip the phone<br>in <span>Kayamkulam</span>'),
mk(phy,'dr-physio-kayamkulam','Dr. Physio','Dr. Physio','Kayamkulam',4.9,58,'096568 02796','919656802796','Vadakke Anjilimoodu Road, Kayamkulam','Dr Physio Kayamkulam',[600,1020],PP,'Physiotherapy clinic in Kayamkulam. New patients do not know if you treat their problem, and calls go unanswered during sessions.','Book your session, skip the phone<br>in <span>Kayamkulam</span>'),
mk(opt,'vidya-opticals-kayamkulam','Vidya Opticals & Eye Clinic','Vidya Opticals','Kayamkulam',5.0,972,'094474 66673','919447466673','Kayamkulam','Vidya Opticals Eye Clinic Kayamkulam',[570,1170],OP,'Optical shop and eye clinic in Kayamkulam. With 972 reviews, eye test enquiries become calls, and walk-ins wait for the optometrist.','Eye test slots, no waiting<br>in <span>Kayamkulam</span>'),
mk(opt,'lens-makers-opticals-oachira','Lens Makers Opticals','Lens Makers Opticals','Oachira',4.9,45,'096334 16566','919633416566','Ochira Road, Oachira','Lens Makers Opticals Oachira',[600,1260],OP,'Optical shop on Ochira Road, Oachira. With 45 reviews, eye test enquiries become calls, and walk-ins wait for the optometrist.','Eye test slots, no waiting<br>in <span>Oachira</span>'),
]
open('kyl_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out], len(B))
