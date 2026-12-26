import ast,re
exec(open('gen_pm.py',encoding='utf-8-sig').read().split("out=[]")[0])
d=mk(phys,'neo-physio-ramapuram','Neo physiotherapy clinic and home care','Neo Physio','Ramapuram',5.0,80,'090489 00269','919048900269','Block Padi, Ramapuram Town','Neo Physiotherapy Clinic Ramapuram',[800,2000],
 "patients can't tell if you treat their problem or if a slot is free, and calls go unanswered during sessions.",
 "Physiotherapy and home care at Block Padi, Ramapuram, open 8 AM to 8 PM every day. Patients can't tell if you treat their problem or if a slot is free, and calls go unanswered during sessions.",
 'Book your session, skip the phone<br>in <span>Ramapuram</span>','Fix: book a session without calling','Choose your problem and session time','Pick your problem, day and time. You see it as one WhatsApp message and confirm.',('#be185d','#9d174d','#fce7f1','#f7c2da'))
d['hours']['Sunday']=[800,2000]
open('neo_configs.txt','w',encoding='utf-8').write('    '+repr(d))

