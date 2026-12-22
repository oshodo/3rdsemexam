// Build-time data access. Reads ../content (papers, answers, derived analysis). Server-only.
import fs from "fs";
import path from "path";

const ROOT = path.join(process.cwd(), "..", "content");
const readJSON = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), "utf-8"));

let _cache = null;
export function db() {
  if (_cache) return _cache;
  const papers = fs.readdirSync(path.join(ROOT, "papers")).filter((f) => f.endsWith(".json"))
    .map((f) => readJSON(path.join("papers", f)))
    .sort((a, b) => a.date.localeCompare(b.date));
  const subjects = [...new Set(papers.map((p) => p.subject))].sort();
  const answers = {};
  for (const s of subjects) {
    try { answers[s] = readJSON(path.join("answers", `${s}.json`)); } catch { answers[s] = {}; }
  }
  const chapters = readJSON("derived/chapters.json");
  const importance = readJSON("derived/importance.json");
  _cache = { papers, subjects, answers, chapters, importance };
  return _cache;
}

export const SUBJECT_NAMES = {
  ds3005: "Public Speaking",
  ec3103: "Introduction to Information Systems",
  ec3114: "Software Modeling and Analysis",
  ec3122: "Web Development",
  ec3123: "Operating Systems Principles",
};
export const subjectName = (s) => SUBJECT_NAMES[s] || s.toUpperCase();

export function paper(id) { return db().papers.find((p) => p.id === id); }
export function papersOf(s) { return db().papers.filter((p) => p.subject === s); }
export function question(key) {
  const [pid, qid] = key.split("#");
  const p = paper(pid);
  return p && { paper: p, q: p.questions.find((q) => q.qid === qid) };
}

// Resolve an answer, following sameAs links. Returns {key, data, via} or null.
export function answerFor(key) {
  const s = key.slice(0, 6);
  const A = db().answers[s] || {};
  let k = key, via = null, guard = 0;
  while (A[k] && A[k].sameAs && guard++ < 10) { via = via || A[k].sameAs; k = A[k].sameAs; }
  return A[k] ? { key: k, data: A[k], via } : null;
}

// Plain, serialisable question bundle for client components.
export function bundle(key) {
  const x = question(key);
  if (!x) return null;
  const { paper: p, q } = x;
  const a = answerFor(key);
  return {
    key, paperId: p.id, paperLabel: p.siteLabel || p.date, qid: q.qid, marks: q.marks, type: q.type || "written",
    section: q.section || null, text: q.text, options: q.options || null, items: q.items || null, table: q.table || null,
    code: q.code || null, figure: q.figure || null, caseText: q.case ? (p.cases || {})[q.case] || null : null,
    topic: db().chapters[p.subject]?.byQuestion?.[key] || "other",
    answer: a ? a.data.answer || null : null, choice: a ? a.data.choice || null : null,
    status: a ? a.data.verificationStatus || null : null, noOfficialKey: a ? !!a.data.noOfficialKey : false,
    confidence: a ? a.data.confidence || null : null, sameAs: a && a.via ? a.via : null,
  };
}

export function topicTitle(s, tid) {
  return db().chapters[s]?.topics.find((t) => t.id === tid)?.title || tid;
}
