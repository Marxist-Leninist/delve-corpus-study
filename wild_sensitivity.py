import re,collections,json,datetime,sys,hashlib
from pathlib import Path
from scipy.stats import chi2
import pyarrow.parquet as pq
d=Path(__file__).resolve().parent
word=re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*",re.U)
exprs=[re.compile(x,re.I) for x in (r"\bdelve\b",r"\bdelve\s+into\b",r"\b(?:delve|delves|delved|delving)\b",r"\b(?:delve|delves|delved|delving)\s+into\b")]
a=collections.defaultdict(lambda:[0]*8); b0=collections.defaultdict(lambda:[0]*8); lo=None; hi=None; matched={}
p=pq.ParquetFile(d/'wild.parquet')
for b in p.iter_batches(columns=['model','timestamp','language','conversation.list.element.role','conversation.list.element.language','conversation.list.element.content'],batch_size=1024):
 for j in b.to_pylist():
  if j['language']!='English': continue
  n=[0]*6; first=None
  for m in j['conversation']:
   if m['role']!='assistant' or m['language']!='English' or not m['content']:continue
   t=m['content']; v=[len(word.findall(t)),*[len(patt.findall(t)) for patt in exprs]]
   n[0]+=1
   for idx,x in enumerate(v,1):n[idx]+=x
   if first is None:first=v
  if not n[1]:continue
  ts=j['timestamp'];lo=ts if lo is None else min(lo,ts);hi=ts if hi is None else max(hi,ts)
  prompt_uses_target=any(m['role']=='user' and m['content'] and exprs[2].search(m['content']) for m in j['conversation'])
  initial=j['conversation'][:2]
  if len(initial)==2 and initial[0]['role']=='user' and initial[1]['role']=='assistant' and initial[1]['language']=='English' and initial[0]['content'] and not prompt_uses_target:
   prompt=' '.join(initial[0]['content'].casefold().split())
   if len(prompt)>=20:
    key=hashlib.sha256(prompt.encode()).digest()
    slot=matched.setdefault(key,{})
    if j['model'] not in slot or ts<slot[j['model']][0]:slot[j['model']]=(ts,first)
  for gr in ([a] if prompt_uses_target else [a,b0]):
   g=gr[j['model']];g[0]+=1;g[7]+=bool(n[3])
   for idx,x in enumerate(n,1):g[idx]+=x
def ci(k,n):
 return [round(float(chi2.ppf(.025,2*k)/2*1e6/n),3) if k else 0,round(float(chi2.ppf(.975,2*k+2)/2*1e6/n),3)]
o={'rows':p.metadata.num_rows,'date_range':[str(lo),str(hi)],'groups':{}}
o['without_user_using_delve_family']={}
for group,data in [('groups',a),('without_user_using_delve_family',b0)]:
 for k,(co,tu,n,*counts,docs) in sorted(data.items()):
  o[group][k]={'conversations':co,'turns':tu,'words':n,'counts':counts,'ppm':[round(x*1e6/n,3) for x in counts],'poisson_95':[ci(x,n) for x in counts],'phrase_conversations':docs}
arms=sorted(a)
pairs=[z for z in matched.values() if set(z)==set(arms)]
o['exact_matched_first_prompts']={'pairs':len(pairs),'models':{}}
for k in arms:
 if not pairs:continue
 n,*cts=[sum(z[k][1][i] for z in pairs) for i in range(5)]
 o['exact_matched_first_prompts']['models'][k]={'words':n,'counts':cts,'ppm':[round(x*1e6/n,3) for x in cts]}
(d/'wild-sensitivity.json').write_text(json.dumps(o,indent=2));print(json.dumps(o))

