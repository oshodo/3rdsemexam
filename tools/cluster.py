"""Group near-identical questions within a subject. Output content/derived/clusters.json.
Duplicate papers (duplicateOf) are kept for display but excluded from repetition counts."""
import json,glob,re,difflib,collections
def norm(t):
    t=t.lower()
    t=re.sub(r"[^a-z0-9 ]+"," ",t)
    return re.sub(r"\s+"," ",t).strip()
def qtext(q):
    s=q['text']
    if q.get('options'): s+=" | "+" ; ".join(q['options'])
    if q.get('items'): s+=" | "+" ; ".join(i if isinstance(i,str) else json.dumps(i) for i in q['items'])
    return s
papers=[json.load(open(f,encoding='utf-8')) for f in sorted(glob.glob('content/papers/*.json'))]
bysub=collections.defaultdict(list)
for p in papers:
    for q in p['questions']:
        bysub[p['subject']].append((p,q))
out={}
for s,lst in bysub.items():
    clusters=[]  # each: {key, members:[...] , rep}
    for p,q in lst:
        t=norm(qtext(q)); kind=q.get('type','sub')
        best=None;br=0
        for c in clusters:
            if c['kind']!=kind: continue
            if any(m['paper']==p['id'] for m in c['members']): continue
            r=difflib.SequenceMatcher(None,t,c['t']).ratio()
            if r>br: br,best=r,c
        thr=0.9 if kind in('mcq','tf') else 0.8
        if best and br>=thr:
            best['members'].append({"paper":p['id'],"n":q["qid"],"dup":bool(p.get('duplicateOf')),"sim":round(br,2)})
        else:
            clusters.append({"kind":kind,"t":t,"members":[{"paper":p['id'],"n":q["qid"],"dup":bool(p.get('duplicateOf')),"sim":1.0}]})
    for i,c in enumerate(clusters):
        c['id']=f"{s}-c{i+1:03d}"; del c['t']
    out[s]=clusters
json.dump(out,open('content/derived/clusters.json','w',encoding='utf-8'),indent=1)
for s,cl in out.items():
    rep=[c for c in cl if len({m['paper'] for m in c['members'] if not m['dup']})>1]
    print(s,len(cl),"clusters;",len(rep),"repeated")
