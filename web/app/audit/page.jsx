import Link from "next/link";
import { db, subjectName, papersOf, answerFor } from "../../lib/data";

export default function Audit() {
  const { subjects, importance } = db();
  const rows = subjects.map((s) => {
    const ps = papersOf(s);
    const keys = ps.flatMap((p) => p.questions.map((q) => `${p.id}#${q.qid}`));
    const A = db().answers[s];
    const res = keys.map((k) => ({ k, a: answerFor(k), direct: A[k] && !A[k].sameAs }));
    const missing = res.filter((r) => !r.a).map((r) => r.k);
    const st = {};
    res.forEach((r) => { if (r.a) { const v = r.a.data.verificationStatus || "unknown"; st[v] = (st[v] || 0) + 1; } });
    const noKey = res.filter((r) => r.a?.data.noOfficialKey).length;
    const medium = res.filter((r) => r.a?.data.confidence === "medium").map((r) => r.k);
    const flagged = ps.filter((p) => p.duplicateOf || (p.notes || []).some((n) => /missing|partial|image-only|low-resolution|faint/i.test(n)));
    return { s, ps, keys, missing, st, noKey, medium, flagged,
      written: res.filter((r) => r.direct).length, aliased: res.filter((r) => r.a && !r.direct).length,
      topics: importance[s].topics.length };
  });
  const tot = (f) => rows.reduce((n, r) => n + f(r), 0);
  return (
    <>
      <h1>Audit dashboard</h1>
      <p className="muted">Coverage and verification status of everything on this site, computed at build time from the content files.</p>
      <div className="grid">
        <div className="card"><div className="kpi">{tot((r) => r.ps.length)}</div>paper files ({tot((r) => r.ps.filter((p) => p.duplicateOf).length)} duplicate)</div>
        <div className="card"><div className="kpi">{tot((r) => r.keys.length)}</div>questions transcribed</div>
        <div className="card"><div className="kpi">{tot((r) => r.keys.length - r.missing.length)}</div>questions with an answer ({tot((r) => r.missing.length)} missing)</div>
        <div className="card"><div className="kpi">{tot((r) => r.noKey)}</div>objective items without an official key</div>
      </div>

      <h2>Per subject</h2>
      <table>
        <thead><tr><th>Subject</th><th>Papers</th><th>Questions</th><th>Written answers</th><th>Linked repeats</th><th>Missing</th><th>Self-checked</th><th>Unverified</th><th>No official key</th><th>Medium confidence</th><th>Topics</th></tr></thead>
        <tbody>
          {rows.map((r) => (
            <tr key={r.s}>
              <td><Link href={`/s/${r.s}/`}>{r.s.toUpperCase()}</Link><div className="muted">{subjectName(r.s)}</div></td>
              <td>{r.ps.length}</td><td>{r.keys.length}</td><td>{r.written}</td><td>{r.aliased}</td>
              <td>{r.missing.length ? <span className="badge b-bad">{r.missing.length}</span> : <span className="badge b-ok">0</span>}</td>
              <td>{r.st["ai-generated-self-checked"] || 0}</td><td>{r.st["ai-generated-unverified"] || 0}</td>
              <td>{r.noKey}</td><td>{r.medium.length}</td><td>{r.topics}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Verification statuses</h2>
      <ul>
        <li><span className="badge">AI model answer</span> <b>ai-generated-unverified</b>: written as a study aid; not checked against an official marking scheme.</li>
        <li><span className="badge b-ok">self-checked</span> <b>ai-generated-self-checked</b>: a worked or numerical answer (Gantt chart, placement, permissions) that was recomputed step by step.</li>
        <li><span className="badge b-warn">no official key</span>: objective item; the key is AI-proposed because no official key is published. Medium-confidence items are listed below.</li>
      </ul>

      <h2>Source papers needing attention</h2>
      <table>
        <thead><tr><th>Paper</th><th>Issue (from transcription notes)</th></tr></thead>
        <tbody>
          {rows.flatMap((r) => r.flagged.map((p) => (
            <tr key={p.id}>
              <td><Link href={`/s/${r.s}/paper/${p.id}/`}>{p.id}</Link></td>
              <td>{p.duplicateOf ? `Duplicate of ${p.duplicateOf}. ` : ""}{(p.notes || []).filter((n) => /missing|partial|image-only|low-resolution|faint/i.test(n)).join(" ")}</td>
            </tr>
          )))}
        </tbody>
      </table>

      <h2>Medium-confidence objective keys</h2>
      <p className="muted">These items are worth checking with your lecturer.</p>
      <ul>
        {rows.flatMap((r) => r.medium.map((k) => {
          const [pid, qid] = k.split("#");
          return <li key={k}><Link href={`/s/${r.s}/paper/${pid}/#${encodeURIComponent(qid)}`}>{k}</Link></li>;
        }))}
      </ul>
    </>
  );
}
