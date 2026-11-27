import re,json,zipfile,collections,math,hashlib
from pathlib import Path
from scipy.stats import chi2
d=Path(__file__).resolve().parent
word=re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*",re.U)
pats=[re.compile(x,re.I) for x in (r"\bdelve\b",r"\bdelve\s+into\b",r"\b(?:delve|delves|delved|delving)\b",r"\b(?:delve|delves|delved|delving)\s+into\b")]
def scan(s):return [len(word.findall(s)),*(len(p.findall(s)) for p in pats)]
groups=collections.defaultdict(lambda:[0]*6)
def add(k,x):
 a=groups[k]
 for i,v in enumerate([1,*x]):a[i]+=v
def clean(s):return re.sub(r"<[^>\n]*>"," ",s)
with zipfile.ZipFile(d/'glowbe-text.zip') as z:
 for c in ['ng','gb','us']:
  for g in ['b','g']:
   s=z.read(f'w_{c}_{g}.txt').decode('cp1252',errors='replace')
   for m in re.split(r'(?m)^##\d+\s+',s)[1:]:
    add(f'GloWbE {c} {g}',scan(clean(m)));add(f'GloWbE {c} all',scan(clean(m)))
with zipfile.ZipFile(d/'ice-ng.zip') as z:
 for f in z.namelist():
  a=f.split('/')
  if len(a)!=5 or not f.endswith('.txt'):continue
  if a[1]=='written part' and 'without speaker tags' in a[2]:
   s=z.read(f).decode('utf-8-sig',errors='replace')
   add('ICE Nigeria written',scan(clean(s)));add('ICE Nigeria '+a[3],scan(clean(s)))
for yr in [2020,2024]:
 with (d/'release'/'data'/f'pubmed_{yr}_sample.txt').open() as f:
  for line in f:
   if line.strip(): add(f'PubMed {yr} release',scan(line))
with (d/'hc3.jsonl').open() as f:
 for line in f:
  j=json.loads(line); h=j['human_answers']; a=j['chatgpt_answers']
  if not(h and a and h[0].strip() and a[0].strip()):continue
  for side,tx in [('human',h[0]),('ChatGPT',a[0])]:
   x=scan(tx);add('HC3 all '+side,x);add('HC3 '+j['source']+' '+side,x)
def ci(k,n):
 return [round((chi2.ppf(.025,2*k)/2 if k else 0)*1e6/n,3),round(chi2.ppf(.975,2*k+2)/2*1e6/n,3)]
out={}
for k,(docs,n,*v) in groups.items():
 if not n:continue
 out[k]={'docs':docs,'words':n,'counts':v,'ppm':[round(c*1e6/n,3) for c in v],'poisson_95':[ci(c,n) for c in v]}
(d/'counts.json').write_text(json.dumps(out,indent=2))
for k,v in out.items():
 if not k.startswith('ICE') or k in ['ICE Nigeria written','ICE Nigeria reportage','ICE Nigeria editorial']:
  print(k,v)

