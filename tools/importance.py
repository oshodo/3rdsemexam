"""Frequency-based importance analysis (Phase 4).
Inputs : content/papers/*.json, content/derived/clusters.json, content/derived/chapters.json,
         content/answers/<subject>.json  ("sameAs" links merge reworded repeats into one group).
Output : content/derived/importance.json and content/derived/IMPORTANCE.md
Nothing here is a prediction of future papers: scores only summarise how often, how heavily and how
recently a question/topic has appeared in the available past papers. Duplicate papers are ignored."""
import json, glob, collections

papers = {p["id"]: p for p in (json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("content/papers/*.json")))}
clusters = json.load(open("content/derived/clusters.json", encoding="utf-8"))
chapters = json.load(open("content/derived/chapters.json", encoding="utf-8"))

def q_of(key):
    pid, qid = key.split("#", 1)
    return papers[pid], next(q for q in papers[pid]["questions"] if q["qid"] == qid)

out = {}; md = ["# Past-paper importance analysis", "",
               "Frequency-based summary of the available past papers (duplicates excluded). "
               "It shows what has been asked most often, not what will be asked next.", ""]
for s in sorted(clusters):
    real = sorted(pid for pid, p in papers.items() if p["subject"] == s and not p.get("duplicateOf"))
    n_papers = len(real); latest2 = set(real[-2:])
    # ---- union-find over question keys: text clusters + sameAs links ----
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b): parent[find(a)] = find(b)
    for c in clusters[s]:
        ks = [f"{m['paper']}#{m['n']}" for m in c["members"]]
        for k in ks: find(k)
        for k in ks[1:]: union(ks[0], k)
    try:
        ans = json.load(open(f"content/answers/{s}.json", encoding="utf-8"))
        for k, v in ans.items():
            if "sameAs" in v: union(k, v["sameAs"])
    except FileNotFoundError:
        ans = {}
    groups = collections.defaultdict(list)
    for k in list(parent): groups[find(k)].append(k)
    byq = chapters[s]["byQuestion"]
    rows = []
    for members in groups.values():
        mem = [k for k in members if not papers[k.split("#")[0]].get("duplicateOf")]
        if not mem: continue
        pids = sorted({k.split("#")[0] for k in mem})
        qs = [q_of(k)[1] for k in mem]
        marks = max(q["marks"] for q in qs)
        rep = max(mem, key=lambda k: k.split("#")[0])  # most recent wording
        kind = q_of(rep)[1].get("type") or "written"
        freq = len(pids)
        score = round(10 * freq / n_papers * 10 + min(marks, 30) * 0.5 + (3 if set(pids) & latest2 else 0), 1)
        rows.append({"rep": rep, "members": sorted(mem), "papers": pids, "frequency": freq,
                     "marks": marks, "type": kind, "topic": byq.get(rep, "other"),
                     "lastSeen": papers[pids[-1]]["date"], "score": score,
                     "text": q_of(rep)[1]["text"][:220]})
    rows.sort(key=lambda r: (-r["score"], -r["marks"], r["rep"]))
    written = [r for r in rows if r["type"] not in ("mcq", "tf")]
    objective = [r for r in rows if r["type"] in ("mcq", "tf")]
    top10 = written[:10]
    # ---- topic statistics ----
    tstats = []
    for t in chapters[s]["topics"]:
        ks = [k for k in t["questions"] if not papers[k.split("#")[0]].get("duplicateOf")]
        if not ks: continue
        pids = sorted({k.split("#")[0] for k in ks})
        tot = sum(q_of(k)[1]["marks"] for k in ks)
        tstats.append({"id": t["id"], "title": t["title"], "questions": len(ks), "papers": len(pids),
                       "coverage": round(len(pids) / n_papers, 2), "marks": tot, "lastSeen": papers[pids[-1]]["date"]})
    allm = sum(t["marks"] for t in tstats) or 1
    for t in tstats:
        t["markShare"] = round(100 * t["marks"] / allm, 1)
        c = t["coverage"]
        t["importance"] = "Very high" if c >= 0.75 else "High" if c >= 0.5 else "Medium" if c >= 0.25 else "Low"
    tstats.sort(key=lambda t: (-t["coverage"], -t["markShare"]))
    out[s] = {"papers": real, "paperCount": n_papers, "topics": tstats, "top10": top10,
              "topObjective": objective[:10], "groups": rows,
              "method": "score = 100*frequency/paperCount + 0.5*min(marks,30) + 3 if asked in either of the two latest papers"}
    # ---- markdown ----
    md += [f"## {s.upper()} ({n_papers} papers)", "", "| Topic | Papers | Coverage | Marks share | Importance |", "|---|---|---|---|---|"]
    md += [f"| {t['title']} | {t['papers']}/{n_papers} | {int(t['coverage']*100)}% | {t['markShare']}% | {t['importance']} |" for t in tstats]
    md += ["", "**Top 10 written questions (by repetition, marks, recency)**", ""]
    md += [f"{i}. ({r['frequency']}× · {r['marks']}m · last {r['lastSeen']}) {r['text'][:140]}" for i, r in enumerate(top10, 1)]
    if objective:
        md += ["", "**Most repeated objective items**", ""]
        md += [f"{i}. ({r['frequency']}×) {r['text'][:120]}" for i, r in enumerate(objective[:10], 1)]
    md.append("")
json.dump(out, open("content/derived/importance.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("content/derived/IMPORTANCE.md", "w", encoding="utf-8").write("\n".join(md).replace("\n\n\n", "\n\n"))
for s, d in out.items():
    print(s, d["paperCount"], "papers;", len(d["groups"]), "question groups; top:", d["top10"][0]["frequency"], "x", d["top10"][0]["text"][:60])
