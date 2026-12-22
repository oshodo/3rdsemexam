import json,glob,sys
papers={json.load(open(f,encoding='utf-8'))['id']:json.load(open(f,encoding='utf-8')) for f in glob.glob('content/papers/*.json')}
cl=json.load(open('content/derived/clusters.json',encoding='utf-8'))
s=sys.argv[1]
out=open(f'source/dump_{s}.txt','w',encoding='utf-8')
for c in cl[s]:
    m=c['members'][0]; p=papers[m['paper']]
    q=next(q for q in p['questions'] if q['qid']==m['n'])
    marks=max(next(x for x in papers[mm['paper']]['questions'] if x['qid']==mm['n'])['marks'] for mm in c['members'])
    out.write(f"### {c['id']} [{marks}m] x{len(c['members'])} ({m['paper']} {m['n']})\n")
    if q.get('case'): out.write(f"CASE {q['case']}: {p['cases'][q['case']][:300]}...\n")
    out.write(q['text']+"\n")
    for k in ('items','options'):
        if q.get(k): out.write("  - "+"\n  - ".join(map(str,q[k]))+"\n")
    if q.get('code'): out.write("CODE:\n"+q['code']+"\n")
    if q.get('table'): out.write("TABLE: "+json.dumps(q['table'],ensure_ascii=False)+"\n")
    if q.get('figure'): out.write("FIGURE: "+str(q['figure'])+"\n")
