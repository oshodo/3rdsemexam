"""Map every past-paper question to a topic area ("chapter") of its subject.
Topic areas are inferred from the questions themselves, not from an official syllabus.
Rules are tried in order on the question text (+ items/options); the first match wins.
OVERRIDE fixes individual questions. Output: content/derived/chapters.json
  {subject: {"topics":[{id,title,questions:[key...]}], "byQuestion":{key: topicId}}}"""
import json, glob, re, collections, sys

RULES = {
 "ec3123": [
  ("linux", "Linux commands, users & permissions", r"linux|ubuntu|octal|chmod|\bcommand|system files|permission"),
  ("distributed", "Distributed systems", r"distributed"),
  ("deadlock", "Deadlock & starvation", r"deadlock|philosoph|starvation"),
  ("scheduling", "CPU scheduling", r"gantt|schedul|round robin|srtf|turnaround|waiting time|central processing unit|\bcpu\b"),
  ("process", "Processes, threads & IPC", r"process state|states of process|program and a process|process creation|multithread|state transition|transitions between the states|communication model|shared memory model|process control"),
  ("os-intro", "OS concepts, types & resource managers", r"what is (an )?operating system|function of an operating system|types of operating|types of operating system|operating system works|aims of operating|\bmanagers?\b|real-time|embedded|support the system components|supports for the system components|non-network|networked operating"),
  ("io", "I/O & device management", r"i/o|device|clock driver|\bbus\b|human-readable"),
  ("memory", "Memory management", r"memory|partition|swap|fragment|first-fit|compaction|paging|page|segment"),
  ("files", "File systems", r"file|hierarch"),
 ],
 "ec3122": [
  ("js", "JavaScript", r"javascript|switch case|for loop|do\.\.\.while|do while|if\.\.\.else|\bfunction\b"),
  ("css", "CSS", r"\bcss\b|cascading style|selector|styling|style"),
  ("html", "HTML", r"html|description list|\btable\b|semantic element|document types|tags?\b|attribute"),
  ("multimedia", "Multimedia (elements, graphics, audio, video)", r"multimedia|graphic|audio|photo editing|bitmap|vector|video"),
  ("design", "Web design, usability & accessibility", r"design|mistake|audience|accessib|browser independence|independence|goals .*web content|web content|nielsen|essential factors"),
  ("web", "The Web & Internet fundamentals", r"world wide web|www|https|internet|browser|web standards|use the web|web development|website"),
 ],
 "ec3114": [
  ("dfd", "Process modelling (DFD, context diagram)", r"data flow|context diagram|\bdfd\b"),
  ("dd", "Data dictionary & data modelling", r"data dictionary|data structures? in data|data elements|entity relationship|\berd\b"),
  ("usecase", "Use case modelling", r"use case|scenario"),
  ("class", "Class & object modelling (OO concepts)", r"class diagram|object[- ]orient|ooad|\bclass\b|object modelling|collaboration diagram"),
  ("dynamic", "Behavioural diagrams (activity, sequence, state)", r"activity diagram|sequence diagram|state diagram|statechart|swim ?lane"),
  ("uml", "UML & software modelling overview", r"uml|unified modeling|software modell?ing|structural|behaviou?ral|functional modelling|types of .*diagrams|modell?ing"),
  ("req", "Requirements engineering & elicitation", r"requirement|fact[- ]finding|elicitation|stakeholder|interview|questionnaire|feasib|risk|investigation technique|srs|prototyp"),
  ("process", "Development process, SDLC & teams", r"sdlc|life cycle|iterative|incremental|analyst|team|fail|project|client-server|architecture"),
 ],
 "ec3103": [
  ("db", "Database design (ERD, normalisation) & decision tools", r"er diagram|normali|index card|decision tree|3nf"),
  ("security", "Security, threats & cybercrime", r"security|vulnerab|threat|cybercrime|abuse|internet of things|artificial intelligence \(ai\)"),
  ("ethics", "Ethics & societal issues of IS", r"ethic|digital divide|deontolog|utilitarian|olpc|one laptop|it careers|centrali[sz]ed data"),
  ("knowledge", "Data, information & knowledge management", r"knowledge|data, information|'data' and 'information'|data and information"),
  ("strategy", "Competitive strategy, agility & e-business", r"competitive|strateg|agil|virtual|customer value|marketplace|business use"),
  ("dev", "Systems development (conversion, prototyping)", r"conversion|prototyp|develop"),
  ("apps", "Business applications (TPS, OSS, MSS)", r"transaction|operations support|management support|executive|decision support"),
  ("systems", "System concepts & IS foundations", r"system|foundation concept"),
 ],
 "ds3005": [
  ("outline", "Speech outlines (Section C)", r"outline for your|an outline|speech outline|informative speech outline|complete the outline"),
  ("persuasive", "Persuasive speaking: appeals, Monroe, reasoning & fallacies", r"persuas|ethos|logos|pathos|kairos|monroe|reasoning|fallac|ad hominem|slippery|bandwagon|tradition|hasty|false cause|premise|question of (value|policy)|satisfaction|visuali[sz]ation stage"),
  ("ethics", "Ethics, plagiarism & ethnocentrism", r"ethnocentr|plagiar|ethic|name-calling|gender bias|egocentr|chauvin"),
  ("listening", "Listening", r"listen|spare brain"),
  ("anxiety", "Speech anxiety & stage fright", r"stage fright|nervous|anxiety|fear of public"),
  ("audience", "Audience analysis & adaptation", r"audience analysis|demographic|questionnaire|survey|situational|analy[sz]e (his|her|the) audience|tailor|frame of reference|kindergarten"),
  ("visual", "Visual aids", r"visual aid|font|handout"),
  ("intro", "Introductions, conclusions & attention getters", r"attention[- ]?getter|hook|introduction|conclusion|credibility|goodwill|preview|rhetorical question|imagine|begins (his|her|their) speech|ending"),
  ("organising", "Organising the body: patterns, transitions, main points", r"organi[sz]ation|organi[sz]e|pattern|order\b|main points|transition|connective|internal preview|spatial|chronological|topical|sequential|design strategy"),
  ("support", "Supporting materials & research", r"supporting|statistic|testimon|example|research|interview|bibliograph|source|virtual librar|median"),
  ("topic", "Topics, purposes & central ideas", r"specific purpose|general purpose|central idea|thesis|topic|brainstorm|informative"),
  ("delivery", "Language & delivery", r"extemporaneous|delivery|vocali[sz]ed|filler|abstract words|concrete|language|appearance|rapport|answering questions"),
  ("basics", "Public speaking basics & communication process", r"conversation|communication|channel|interference|feedback|critical thinking"),
 ],
}
OVERRIDE = {
 # key: topicId (manual fixes after reviewing the unmapped/misfiled list)
 "ec3123-2024-05-13#4(c)(iii)": "linux", "ec3123-2025-11-19#4(c)(iii)": "linux",
 "ec3123-2024-09-27#4(b)": "io",
 "ec3114-2023-01-05#3(c)(i)": "req", "ec3114-2023-10-06#4(a)": "class", "ec3114-2025-11-17#1(b)": "req",
 "ec3103-2025-05-23#3(c)": "ethics",
 "ds3005-2019-12-16#A6": "listening", "ds3005-2019-12-17#A6": "listening",
 "ds3005-2019-12-16#A16": "organising", "ds3005-2019-12-17#A16": "organising",
 "ec3122-2023-01-03#4(c)": "css", "ec3122-2023-05-28#3(b)": "html", "ec3122-2023-09-29#3(a)": "html",
 "ec3114-2025-11-17#2(b)": "usecase", "ec3114-2023-05-18#2(c)": "dynamic", "ec3114-2023-10-06#4(b)": "dynamic",
 "ec3114-2024-05-24#2(a)": "req", "ec3114-2025-05-20#2(b)": "dynamic", "ec3114-2025-11-17#1(d)": "uml",
 "ec3114-2023-05-18#3(c)": "dynamic", "ec3114-2023-10-06#3(c)": "dfd", "ec3114-2026-02-18#2(b)": "dynamic",
 "ds3005-2019-12-16#A20": "organising", "ds3005-2019-12-17#A20": "organising",
 "ds3005-2019-12-16#B17": "organising", "ds3005-2019-12-17#B17": "organising", "ds3005-2025-01-06#A11": "audience",
 "ec3103-2023-09-29#2(a)(ii)": "dev", "ec3103-2026-02-18#1(d)": "strategy",
}

def qtext(p, q):
    s = q["text"]
    for k in ("items", "options"):
        if q.get(k): s += " | " + " ; ".join(x if isinstance(x, str) else json.dumps(x) for x in q[k])
    return s.lower()

papers = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob("content/papers/*.json"))]
out = {}; unmapped = collections.defaultdict(list)
for s, rules in RULES.items():
    topics = {tid: {"id": tid, "title": title, "questions": []} for tid, title, _ in rules}
    topics["other"] = {"id": "other", "title": "Other", "questions": []}
    byq = {}
    for p in papers:
        if p["subject"] != s: continue
        for q in p["questions"]:
            k = f"{p['id']}#{q['qid']}"; t = qtext(p, q)
            tid = OVERRIDE.get(k)
            if not tid:  # stem first, then stem + items/options
                stem = q["text"].lower()
                tid = next((tid for tid, _, rx in rules if re.search(rx, stem)), None) or \
                      next((tid for tid, _, rx in rules if re.search(rx, t)), "other")
            byq[k] = tid; topics[tid]["questions"].append(k)
            if tid == "other": unmapped[s].append((k, q["text"][:110]))
    out[s] = {"topics": [v for v in topics.values() if v["questions"]], "byQuestion": byq}
json.dump(out, open("content/derived/chapters.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for s, d in out.items():
    print(s, {t["id"]: len(t["questions"]) for t in d["topics"]})
for s, lst in unmapped.items():
    for k, t in lst: print("UNMAPPED", k, "|", t)
if "-v" in sys.argv:
    want = sys.argv[sys.argv.index("-v") + 1]
    for t in out[want]["topics"]:
        print("==", t["id"])
        for k in t["questions"]:
            p = next(p for p in papers if p["id"] == k.split("#")[0]); q = next(q for q in p["questions"] if q["qid"] == k.split("#")[1])
            print("  ", k[7:], q["text"][:90].replace("\n", " "))
