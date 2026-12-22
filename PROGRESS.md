# ExamPrep progress (resumed 2026-12-22)
- Phase 1-2 DONE: 37 papers transcribed -> content/papers/*.json (each question has unique `qid`).
  Partial papers: ds3005-2023-05-17, ds3005-2023-09-25, ds3005-2026-02-27 (missing pages). ds3005-2019-12-16 = duplicate of -17.
- Clustering: tools/cluster.py -> content/derived/clusters.json (no same-paper merges).
- Answers DONE for all 5 subjects (842 questions): answers_src/<subject>.py -> tools/build_answers.py -> content/answers/<subject>.json
  ec3114 100/100, ec3122 103/103, ec3123 133/133 (2025-11 aliases 2024-05; 2026-02 aliases 2025-06),
  ec3103 51/51, ds3005 455/455.
  ds3005 objective items: keys in answers_src/ds3005_key1.txt + ds3005_key2.txt (295 unique items), matched by
  text+option set so reordered options get the right letter; every one flagged noOfficialKey + confidence (309 high, 21 medium).
  verificationStatus: ai-generated-unverified, or ai-generated-self-checked for recomputed numerical answers.
- Phase 3 DONE: tools/chapters.py -> content/derived/chapters.json (topic areas inferred from questions, not an official
  syllabus; keyword rules + OVERRIDE list; 0 unmapped).
- Phase 4 DONE: tools/importance.py -> content/derived/importance.json + IMPORTANCE.md (topic coverage/mark share,
  Top 10 written questions, top objective items; groups merge text clusters + answer sameAs links). Frequency only, not prediction.
- Phase 5-10 DONE: Next.js 15 static site in web/ (gold/cream theme, reads ../content at build time, no database):
  / home, /s/<subject>/ (topic importance table, Top 10, top objective items, papers), /s/<s>/paper/<id>/ (questions +
  model answers + status badges), /s/<s>/topic/<topic>/ (topic bank, repeats grouped), /s/<s>/revision/ (topics ranked,
  key questions, localStorage checklist), /s/<s>/mock/ (mock from REAL past questions only, latest complete paper's
  structure, same type+marks, prefers same topic, no repeats; objective auto-scoring vs AI keys), /audit/.
  Build: cd web && npx next build  -> web/out (95 pages).  Dev: npm run dev (port 3005).
  Screenshot check: node tools/shots.mjs <dir> <paths...> (MSYS_NO_PATHCONV=1 in Git Bash). Verified 2026-12-22, no JS errors.
- Rebuild pipeline after content edits: build_answers.py -> chapters.py -> importance.py -> next build.
- Not done (needs user permission): public deployment (e.g. Vercel); Supabase not needed.
