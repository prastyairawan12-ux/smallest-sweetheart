import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0]
c=json.load(open('/input/'+f))
m=c['message'];h=c['history']
mw={x.lower()for x in w(m)if len(x)>2}
u=[x[6:]for x in h if x[:6]=='user: ']
p=[x[11:]for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower()in mw for x in w(l)):
  for y in n(l):
   if y not in r:r.append(y)
s=' and '.join(r)
t=['i remember %s.'%s,'thinking of %s again.'%s,'you mentioned %s.'%s]if r else['tell me all about it.','i am all ears.','go on, i am listening.']
a='%s, %s! '%(c['name'],M[c['mood']])
q=lambda z:[x.lower()for x in w(z)]
v=a+t[len(m)%3]
if p and q(v)==q(p[-1]):
 for y in t:
  if q(a+y)!=q(p[-1]):v=a+y;break
 else:v+=' really.'
e=[];d=''
for y in n(m):
 b=('noted: 'if not d else', ')+y
 if len(d)+len(b)>100:e.append(d);d='noted: '+y
 else:d+=b
if d:e.append(d)
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':v,'remember':e})+'\n')
