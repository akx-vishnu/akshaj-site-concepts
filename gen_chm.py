import copy, ast
import build_demos as b
B={x['slug']:x for x in b.BUSINESSES}
SAL=B['glamora-salon-muhamma']; PHY=B['olympus-physio-elamkulam']; OPT=B['kurians-opticals-cherthala']; DEN=B['d-care-dental-cherthala']
D6=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']; D7=D6+['Sunday']
def mk(base,slug,name,short,cat,area,rating,rn,phone,wa,addr,hrs,lead,problem,h1,fixh2):
    old=dict(name=base['name'],short=base['short'],addr=base['address'],mapq=base['map_q'],phone=base['phone'],wa=base['wa_num'],slug=base['slug'],area=base['area'],cat=base['category'])
    pairs=[(old['name'],name),(old['short'],short),(old['addr'],addr),(old['mapq'],name+' Kerala'),(old['phone'],phone),(old['wa'],wa),(old['slug'],slug),(old['area'],area)]
    def rec(o):
        if isinstance(o,str):
            for a,c in pairs: o=o.replace(a,c)
            return o
        if isinstance(o,list): return [rec(x) for x in o]
        if isinstance(o,tuple): return tuple(rec(x) for x in o)
        if isinstance(o,dict): return {k:rec(v) for k,v in o.items()}
        return o
    d=rec(copy.deepcopy(base))
    d['category']=cat; d['logo_sub']=f'{cat} · {area}'; d['person']['tag']=cat
    d['mark']=short[0]; d['person']['initials']=short[0]
    d['rating']=rating; d['reviews_n']=str(rn)
    d['facts']=[(f'{rating} ★','on Google'),(str(rn),'Google reviews'),(area,'visit us')]
    d['why'][0]=(f'{rating} on Google',f'From {rn} reviews.')
    d['why'][1]=('Easy to find',addr+'.')
    d['address']=addr; d['map_q']=name+' Kerala'
    d['hours']=hrs
    d['lead']=lead; d['h1']=h1.replace('{A}',area)
    d['fix']['problem']=problem; d['fix']['h2']=fixh2
    return d
def H(days,a,b2): return {x:[[a,b2]] for x in days}
out=[]
S_h1='Check a free slot in seconds<br>in <span>{A}</span>'
O_h1='Eye test slots, no waiting<br>in <span>{A}</span>'
P_h1='Book your session, skip the phone<br>in <span>{A}</span>'
D_h1='Book your dental visit,<br>skip the call in <span>{A}</span>'
def sal(slug,name,short,cat,area,r,n,ph,wa,addr,hrs,desc,problem):
    out.append(mk(SAL,slug,name,short,cat,area,r,n,ph,wa,addr,hrs,f'{cat} at {addr}. {desc}',problem,S_h1,f'Pick your service and a free slot at {short}'))
sal('pearl-salon-chengannur','Pearl Salon','Pearl Salon','Family salon','Chengannur',4.6,157,'062359 20223','916235920223','Nandavan Junction, IHRD College Road, Chengannur',H(D6,570,1110),
 'With 157 reviews, new customers keep messaging to ask which services you offer and when a slot is free.','new customers keep messaging to ask which services you offer and when a slot is free.')
sal('lacyrils-family-salon-chengannur','Lacyrils Family Salon','Lacyrils Salon','Family salon','Chengannur',4.9,49,'097477 35547','919747735547','Bethel Junction, Chengannur',{**H(D6,570,1170),'Sunday':[[630,1170]]},
 'Customers have to message again and again just to see your work and find a free slot.','customers have to message again and again just to see your work and find a free slot.')
sal('izosi-beauty-chengannur','IZOSI Beauty Parlour & Fashion Studio','IZOSI Beauty','Beauty parlour & fashion studio','Chengannur',4.7,118,'094005 90022','919400590022','Aiswarya Textiles Building, opposite KSRTC Bus Station, Chengannur',{**H(D6,570,1140),'Sunday':[[570,1080]]},
 'Brides and party guests ask in chats whether a date is free, and answering takes your day.','brides and party guests ask in chats whether a date is free, and answering takes your day.')
sal('royal-roots-unisex-chengannur','Royal Roots Unisex Saloon','Royal Roots','Unisex salon','Chengannur',4.5,170,'087145 71110','918714571110','ITI Junction, Chengannur',H(D7,600,1260),
 'Open 10 AM to 9 PM, so walk-ins and calls pile up and people cannot tell when it is quiet.','walk-ins and calls pile up, and people cannot tell when it is quiet.')
sal('shilpa-beauty-mavelikara','Shilpa Beauty Parlour & Herbal Treatment','Shilpa Beauty','Beauty parlour','Mavelikara',4.9,97,'097475 83433','919747583433','Bishop Moore College Road, Kallumala, Mavelikara',H(D6,600,1140),
 'Herbal treatment enquiries and booking questions come in as repeated messages and calls.','herbal treatment enquiries and booking questions come in as repeated messages and calls.')
sal('unique-beauty-lounge-mavelikara','Unique Beauty Lounge','Unique Beauty Lounge','Beauty lounge','Mavelikara',4.6,192,'094961 18752','919496118752','East of Mitchel Junction, Mavelikara',H(D7,600,1140),
 'With 192 reviews, bookings and price questions arrive as chats all day.','bookings and price questions arrive as chats all day, and a free slot is hard to see.')
sal('glam-n-glow-mavelikara',"Glam N' Glow by Sheeja","Glam N' Glow",'Beauty salon','Mavelikara',4.8,74,'094479 94799','919447994799','near LIC Office, Old Mavelikkara, Mavelikara',{**H(D6,570,1170),'Sunday':[[600,1110]]},
 'Customers keep asking about services and free slots, and each reply takes time.','customers keep asking about services and free slots, and each reply takes time.')
sal('siyas-beauty-mavelikara',"Siya's Natural Beauty Parlour For Ladies","Siya's Beauty",'Beauty parlour','Mavelikara',4.6,45,'093889 55852','919388955852','Old Mavelikkara, Mavelikara',H(D7,480,1200),
 'Open 8 AM to 8 PM every day, yet new customers cannot see your services or a free slot without messaging.','new customers cannot see your services or a free slot without messaging.')
out.append(mk(OPT,'kurians-opticals-chengannur','Kurians Opticals','Kurians Opticals','Optical shop & eye care','Chengannur',4.5,37,'095443 81188','919544381188','St Thomas Malankara Church Building, SH 1, opposite Guru Mandiram, Chengannur',H(D6,570,1170),
 'Optical shop & eye care opposite Guru Mandiram, Chengannur. People phone to ask if the optometrist is free before travelling.','people phone to ask if the optometrist is free before they travel.',O_h1,'Book a free-slot eye test at Kurians Opticals'))
out.append(mk(OPT,'kurians-opticals-mavelikara','Kurians Opticals Mavelikara','Kurians Opticals','Optical shop & eye care','Mavelikara',4.9,103,'081118 82969','918111882969','AVJ Junction, opposite Ayyappas Textiles, Mavelikara',H(D6,570,1170),
 'Optical shop & eye care at AVJ Junction, Mavelikara. With 103 reviews, eye test enquiries become calls, and walk-ins wait for the optometrist.','eye test enquiries become calls, and walk-ins wait when the optometrist is busy.',O_h1,'Book a free-slot eye test at Kurians Opticals'))
out.append(mk(PHY,'dwaraka-rehabs-mavelikara',"Dr AJNU's Dwaraka Rehabs",'Dwaraka Rehabs','Physiotherapy clinic','Mavelikara',4.9,109,'085471 04555','918547104555','Kallumala, Mavelikara',H(D7,540,1020),
 'Physiotherapy clinic at Kallumala, Mavelikara. New patients do not know if you treat their problem, and calls go unanswered during sessions.',"new patients don't know if you treat their problem, and calls go unanswered during sessions.",P_h1,'Choose your problem and session time'))
out.append(mk(PHY,'nediyathu-physio-mavelikara','Nediyathu Physiotherapy & Speech - Hearing Centre','Nediyathu Physio','Physiotherapy centre','Mavelikara',4.6,94,'094474 63257','919447463257','near Sree Karayamvattam Hanuman Temple, Mavelikara',H(D6,540,1140),
 'Physiotherapy and speech-hearing care near Sree Karayamvattam Hanuman Temple, Mavelikara. Patients phone to ask what you treat and when a session is free.','patients phone to ask what you treat and when a session is free.',P_h1,'Choose your problem and session time'))
out.append(mk(DEN,'dr-sreejas-dental-mavelikara',"Dr. Sreeja's Dental Studio","Dr. Sreeja's Dental",'Dental clinic','Mavelikara',5.0,53,'085900 71412','918590071412','Court Road, opposite KSEB, Mavelikara',H(D6,600,1110),
 'Dental clinic on Court Road, Mavelikara. New patients can only learn about a free slot by phoning, and calls go unanswered while you are treating.','patients can only learn about a free slot by phoning, and calls go unanswered while you are treating.',D_h1,"Pick your treatment and slot at Dr. Sreeja's Dental"))
open('chm_configs.txt','w',encoding='utf-8').write(',\n'.join('    '+repr(d) for d in out))
print([d['slug'] for d in out])
