import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I'and w[0].isupper()
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
c=json.load(open('/input/'+i,encoding='utf-8'))
n,m,h,g=c['name'],c['mood'],c['history'],c['message']
q={w.lower()for w in W(g)if len(w)>2}
r=[]
for x in h:
 if x[:6]=='user: ':
  l=x[6:]
  if any(len(w)>2 and w.lower()in q for w in W(l)):r+=[w for w in W(l)if N(w)and w not in r]
M='happy sad tired anxious angry excited lonely bored'.split()
V='yay sorry rest breathe vent woohoo beside game'.split()
w=V[M.index(m)]
s=n+', '+w+'! '+('I remember '+' and '.join(r)+'.'if r else'tell me more.')
if len(s)>400 and r:s=n+', '+w+'! '+' '.join(r)
p=[x[11:]for x in h if x[:11]=='companion: ']
if p:
 q=[w.lower()for w in W(p[-1])]
 while[w.lower()for w in W(s)]==q:s+=' again'
d=[]
for w in W(g):
 if N(w)and w not in d:d+=[w]
e=[];t=''
for w in d:
 v=w if not t else t+' '+w
 if len(v)>96:e+=['met '+t];t=w
 else:t=v
if t:e+=['met '+t]
open('/output/'+i[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e[:10]},ensure_ascii=False)+'\n')
