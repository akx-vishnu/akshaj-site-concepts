import re
s=open('build_demos.py',encoding='utf-8-sig').read()
slugs=['ideal-dental-ramanattukara','divyakarunyam-dental-ramanattukara','cooperative-physio-chalappuram','tonys-physio-kozhikode','physioplus-mankave','sportz-pluz-thondayad','glamourize-beauty-thondayad','dora-bridal-karaparamba','flaunt-lounge-chevayoor','neemas-tanuf-opticals-chevayoor','new-vision-opticals-feroke','theiacare-eyecare-kozhikode','moonnamthodi-bed-palace-paramba']
f=lambda v:(v//100)*60+v%100
for slug in slugs:
    i=s.index("'slug': '%s'"%slug); a=s.index("'hours': {",i); b=s.index("'hours_ph'",a)
    seg=re.sub(r'\[(\d+), (\d+)\]',lambda m:'[%d, %d]'%(f(int(m[1])),f(int(m[2]))),s[a:b])
    s=s[:a]+seg+s[b:]
open('build_demos.py','w',encoding='utf-8').write(s)
