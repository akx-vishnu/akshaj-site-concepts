import re
s=open('build_demos.py',encoding='utf-8-sig').read()
for slug in ['medico-dental-perinthalmanna','white-smile-dental-anamangad','malabar-dental-perinthalmanna','olympus-physio-elamkulam','neo-physio-ramapuram']:
    i=s.index("'slug': '%s'"%slug); a=s.index("'hours': {",i); b=s.index("'hours_ph'",a)
    seg=s[a:b]
    seg2=re.sub(r'\[(\d+), (\d+)\]',lambda m:'[%d, %d]'%((int(m[1])//100)*60+int(m[1])%100,(int(m[2])//100)*60+int(m[2])%100),seg)
    s=s[:a]+seg2+s[b:]
open('build_demos.py','w',encoding='utf-8').write(s)
