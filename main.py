import json,os,re
W=re.compile(r'[^\W_]+').findall
M='happy sad tired anxious angry excited lonely bored'.split()
V='yay sorry rest breathe vent woohoo beside game'.split()
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
D=lambda a:list(dict.fromkeys(a))
for f in os.listdir('/input'):
 if'.in'in f:
  c=json.load(open('/input/'+f,'rb'));n=c['name'];h=c['history'];m=c['message']
  g={w.lower()for w in W(m)if w[2:]}
  u=[x[6:]for x in h if x[:1]=='u']
  b=[l for l in u if any(w[2:]and w.lower()in g for w in W(l))]
  r=D([y for l in b for y in N(l)])
  p=f"{n}, {V[M.index(c['mood'])]} {len(h)+1} {' '.join(r)}"
  open('/output/'+f[:-3]+'.out','wb').write(json.dumps({'reply':p,'remember':D(N(m))}).encode())
