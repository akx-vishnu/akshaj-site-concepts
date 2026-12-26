import ast,copy
L=open('kzd_configs.txt',encoding='utf-8').read().split('\n')
dent=ast.literal_eval(L[0].strip().rstrip(','))
phys=ast.literal_eval(L[2].strip().rstrip(','))
def mk(base,slug,name,short,area,rating,rn,phone,wa,addr,mapq,hrs,problem,lead,h1,eyebrow,fixh2,sub,color=None):
    d=copy.deepcopy(base)
    s=repr(d)
    old=dict(name=base['name'],short=base['short'],area=base['area'],addr=base['address'],mapq=base['map_q'],phone=base['phone'],wa=base['wa_num'],slug=base['slug'])
    for k,v in [('name',name),('short',short),('area',area),('addr',addr),('mapq',mapq),('phone',phone),('wa',wa),('slug',slug)]:
        s=s.replace(old[k],v)
    d=ast.literal_eval(s)
    d['mark']=short[0]; d['person']['initials']=short[0]
    d['rating']=rating; d['reviews_n']=str(rn)
    d['facts']=[(f'{rating} ★','on Google'),(str(rn),'Google reviews'),(area,'visit us')]
    d['why'][0]=(f'{rating} on Google',f'From {rn} reviews.')
    d['hours']={x:[hrs] for x in ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']}
    d['lead']=lead; d['h1']=h1
    d['fix']['problem']=problem; d['fix']['eyebrow']=eyebrow; d['fix']['h2']=fixh2; d['fix']['sub']=sub
    if color: d['color'],d['color_dk'],d['tint'],d['tint2']=color
    return d
out=[]
out.append(mk(dent,'medico-dental-perinthalmanna','Medico Dental Centre','Medico Dental','Perinthalmanna',4.9,268,'092072 78877','919207278877','Silver Plaza building, KSHB Colony, near Government Hospital, Perinthalmanna','Medico Dental Centre Perinthalmanna',[930,2100],
 'patients phone again and again to ask if an evening slot is free, and calls go unanswered while you are treating.',
 'Dental care open till 9 PM at Silver Plaza, KSHB Colony, Perinthalmanna. Long hours mean patients phone to ask "is an evening slot free?", and calls go unanswered while you are treating.',
 'Evening slots, booked<br>without a call in <span>Perinthalmanna</span>','Fix: no more phone queue','See free slots and book at Medico Dental in 20 seconds','Pick a treatment, day and time. WhatsApp opens with the request filled in, so the front desk only has to say yes.'))
out.append(mk(dent,'white-smile-dental-anamangad','White Smile Dental & Orthodontics','White Smile Dental','Anamangad',4.9,393,'079092 01200','917909201200','VT Tower, Anamangad','White Smile Dental and Orthodontics Anamangad',[930,1900],
 'braces and check-up enquiries arrive as repeated calls and chats, and the desk spends the day answering "is a slot free?".',
 'Dental and orthodontic care at VT Tower, Anamangad. A busy practice means braces and check-up enquiries arrive as repeated calls and chats, and the desk spends the day answering "is a slot free?".',
 'Braces and check-up slots,<br>booked in <span>Anamangad</span>','Fix: no more slot questions','Pick your treatment and slot at White Smile Dental','Pick a treatment, day and time. WhatsApp opens with the request filled in, so the front desk only has to say yes.',('#0f766e','#115e59','#e3f5f2','#bfe6e0')))
out.append(mk(dent,'malabar-dental-perinthalmanna','Malabar Dental Clinic Perinthalmanna','Malabar Dental','Perinthalmanna',4.9,43,'096451 24024','919645124024','Shahana Complex, Housing Colony Rd, Perinthalmanna','Malabar Dental Clinic Perinthalmanna',[1000,1830],
 'patients can only learn about free slots by phoning, and calls go unanswered while you are treating.',
 'Dental care at Shahana Complex, Housing Colony Road, Perinthalmanna. New patients can only learn about a free slot by phoning, and calls go unanswered while you are treating.',
 'Book your dental visit,<br>skip the call in <span>Perinthalmanna</span>','Fix: no more phone queue','See free slots and book at Malabar Dental in 20 seconds','Pick a treatment, day and time. WhatsApp opens with the request filled in, so the front desk only has to say yes.',('#7c3aed','#6d28d9','#f1eafd','#ddd0f9')))
out.append(mk(phys,'olympus-physio-elamkulam','Olympus Physiotherapy Centre','Olympus Physio','Elamkulam',5.0,47,'085474 43083','918547443083','near Oruma Family Medical Centre, Elamkulam','Olympus Physiotherapy Centre Elamkulam',[900,1700],
 "new patients don't know if you treat their problem, and calls go unanswered during sessions.",
 "Physiotherapy care near Oruma Family Medical Centre, Elamkulam. New patients don't know if you treat their problem, and calls go unanswered during sessions.",
 'Book your session, skip the phone<br>in <span>Elamkulam</span>','Fix: book a session without calling','Choose your problem and session time','Pick your problem, day and time. You see it as one WhatsApp message and confirm.',('#0369a1','#075985','#e3f1fa','#bddff2')))
open('pm_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
