"""Build content/answers/<subject>.json from answers_src/<subject>.py.
Each src module defines ANS = {"<paperId>#<qid>": markdown or dict} and optional ALIAS = {key: key}.
Questions whose normalised text (incl. options/items/case) is >=0.97 similar to an answered question
in another paper, with the same marks, are aliased automatically. Reports missing answers."""
import json,glob,re,difflib,importlib.util,sys,os
sys.path.insert(0,'tools')
def norm(t): return re.sub(r"\s+"," ",re.sub(r"[^a-z0-9 ]+"," ",t.lower())).strip()
def full(p,q):
    s=q['text']+" | "+json.dumps(q.get('options') or q.get('items') or '')+json.dumps(q.get('table') or '')+(q.get('code') or '')
    if q.get('case'): s+=" | "+p['cases'][q['case']][:400]
    return norm(s)
papers=[json.load(open(f,encoding='utf-8')) for f in sorted(glob.glob('content/papers/*.json'))]
subs=sys.argv[1:] or sorted({p['subject'] for p in papers})
for s in subs:
    src=f'answers_src/{s}.py'
    if not os.path.exists(src): print(s,'no source'); continue
    spec=importlib.util.spec_from_file_location(s,src); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    ANS=dict(mod.ANS); ALIAS=dict(getattr(mod,'ALIAS',{})); STATUS=getattr(mod,'STATUS',{})
    qs=[(p,q,f"{p['id']}#{q['qid']}") for p in papers if p['subject']==s for q in p['questions']]
    texts={k:full(p,q) for p,q,k in qs}; marks={k:q['marks'] for p,q,k in qs}
    bad=[k for k in list(ANS)+list(ALIAS) if k not in texts]
    if bad: print('UNKNOWN KEYS',bad)
    out={}; missing=[]
    for p,q,k in qs:
        if p.get('duplicateOf'):
            ALIAS.setdefault(k,f"{p['duplicateOf']}#{q['qid']}")
        if k in ANS: continue
        if k in ALIAS: continue
        best=None
        for a in ANS:
            if a.split('#')[0]==p['id'] or marks[a]!=marks[k]: continue
            if difflib.SequenceMatcher(None,texts[k],texts[a]).ratio()>=0.97: best=a;break
        if best: ALIAS[k]=best
        else: missing.append(k)
    for k,v in ANS.items():
        d=v if isinstance(v,dict) else {"answer":v}
        d.setdefault("verificationStatus",STATUS.get(k,"ai-generated-unverified"))
        out[k]=d
    for k,a in ALIAS.items():
        while a in ALIAS: a=ALIAS[a]
        out[k]={"sameAs":a}
    json.dump(out,open(f'content/answers/{s}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print(f"{s}: {len(ANS)} written, {len(ALIAS)} aliased, {len(missing)} missing of {len(qs)}")
    open(f"source/missing_{s}.txt","w").write("\n".join(missing))
