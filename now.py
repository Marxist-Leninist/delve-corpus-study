import collections,zipfile,re,json,hashlib,sys,csv
from pathlib import Path
from urllib.parse import urlsplit
from scipy.stats import chi2
d=Path(__file__).resolve().parent
word=re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
q=re.compile(r"\bdelve\b",re.I)
p=re.compile(r"\bdelve\s+into\b",re.I)
i=re.compile(r"\b(?:delve|delves|delved|delving)\b",re.I)
ip=re.compile(r"\b(?:delve|delves|delved|delving)\s+into\b",re.I)
tag=re.compile(r'<[^>\r\n]+>')
cu={'GB','NG','US'}; lo,hi=2010,2021
meta={}
with zipfile.ZipFile(d/'now-sources.zip') as z,z.open('now-sources.txt') as f:
 for row in f:
  a=row.decode('utf-8',errors='replace').strip().split('\t',4)
  if len(a)!=5 or not a[0].isdigit() or a[2] not in cu or not re.fullmatch(r'\d\d-\d\d-\d\d',a[1]):continue
  y=int(a[1][:2])+2000
  if lo<=y<=hi:
   try: domain=urlsplit(a[3]).hostname or ''
   except ValueError: continue
   if domain: meta[a[0].encode()]=(a[2],y,domain.lower().removeprefix('www.'))
seen={}; rejects=collections.Counter(); neg=set()
with zipfile.ZipFile(d/'now-text.zip') as z:
 for member in sorted(z.namelist()):
  m=re.fullmatch(r'(\d\d)-(GB|NG|US)\.txt',member)
  if not m or not lo<=int(m[1])+2000<=hi:continue
  with z.open(member) as f:
   for ln in f:
    row=re.match(rb'@@(\d+)\s+(.+)',ln)
    if not row:continue
    ident=row[1]
    if ident not in meta:rejects['missing_metadata']+=1;continue
    c,y,host=meta[ident]
    if (c,y)!=(m[2],int(m[1])+2000):
     rejects['text_metadata_country_or_year_mismatch']+=1;continue
    t=row[2].decode('utf-8',errors='replace')
    if re.match(r'\s*(?:<\w+>\s*)*comments?\b',t,re.I):
     rejects['leading_comment_heading']+=1;continue
    t=tag.sub(' ',t).strip()
    w=len(word.findall(t))
    if w<30:
     rejects['short']+=1;continue
    h=hashlib.sha256(' '.join(t.casefold().split()).encode()).digest()
    if h in neg:rejects['duplicate_cross_country']+=1;continue
    if h in seen:
     c0=seen[h][0];rejects['duplicates']+=1
     if c!=c0:seen.pop(h);neg.add(h);rejects['cross_country_groups']+=1
     continue
    seen[h]=(c,y,host,w,*[len(v.findall(t)) for v in [q,p,i,ip]])
a=collections.defaultdict(lambda:[0]*6)
hit_docs=collections.Counter(); domains=collections.defaultdict(set); hosts=collections.defaultdict(lambda:[0]*6)
for c,y,host,*v in seen.values():
 hit_docs[c,y]+=bool(v[2]); domains[c].add(host)
 for key in [(c,y),(c,0)]:
  for j,x in enumerate([1,*v]):a[key][j]+=x
 for j,x in enumerate([1,*v]):hosts[c,host][j]+=x
years=[y for y in range(lo,hi+1) if all(a[c,y][1]>0 for c in cu)]
assert len(years)>=6 and all(a[c,0][1]>0 for c in cu)
for c in cu:a[c,0]=[sum(a[c,y][j] for y in years) for j in range(6)]
def ci(k,n):
 return [round(float(chi2.ppf(.025,2*k)/2*1e6/n),3) if k else 0,round(float(chi2.ppf(.975,2*k+2)/2*1e6/n),3)]
def result(v):
 docs,n,*counts=v
 return {'articles':docs,'words':n,'counts':counts,'ppm':[round(x*1e6/n,3) for x in counts],'poisson_95':[ci(x,n) for x in counts]}
out={'years':years,'rejected':dict(rejects),'countries':{},'by_year':{}}
weights={y:min(a[c,y][1] for c in cu) for y in years}
for c in sorted(cu):
 v=a[c,0];out['countries'][c]=result(v)
 k=out['countries'][c]
 k['outlets']=len(domains[c])
 k['phrase_hit_articles']=sum(hit_docs[c,y] for y in years)
 k['year_standardized_ppm']=[round(sum(weights[y]*a[c,y][j]/a[c,y][1] for y in years)*1e6/sum(weights.values()),3) for j in range(2,6)]
 ex=[]
 for (cc,h),hstats in hosts.items():
  if cc==c and hstats[1]<v[1]:
   ex.append([(v[j]-hstats[j])/(v[1]-hstats[1])*1e6 for j in range(2,6)])
 k['leave_one_outlet_out_range_ppm']=[[round(min(x),3),round(max(x),3)] for x in zip(*ex)]
 out['by_year'][c]={y:{**result(a[c,y]),'phrase_hit_articles':hit_docs[c,y]} for y in years}
(d/'now-counts.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='by_year'}))

