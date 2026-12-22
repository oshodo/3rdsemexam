import Link from "next/link";
import { db, subjectName, papersOf, topicTitle } from "../../../lib/data";
import SubjectTabs from "../../../components/Tabs";

export function generateStaticParams() { return db().subjects.map((subject) => ({ subject })); }

export default async function Subject({ params }) {
  const { subject: s } = await params;
  const imp = db().importance[s];
  const ps = papersOf(s);
  return (
    <>
      <div className="muted">{s.toUpperCase()}</div>
      <h1>{subjectName(s)}</h1>
      <SubjectTabs s={s} />

      <h2>Topic importance</h2>
      <p className="muted">Coverage = share of the {imp.paperCount} past papers in which the topic appears. This shows frequency in past papers, not a prediction.</p>
      <table>
        <thead><tr><th>Topic</th><th>Papers</th><th style={{ width: "28%" }}>Coverage</th><th>Marks share</th><th>Importance</th><th>Last seen</th></tr></thead>
        <tbody>
          {imp.topics.map((t) => (
            <tr key={t.id}>
              <td><Link href={`/s/${s}/topic/${t.id}/`}>{t.title}</Link> <span className="muted">({t.questions} q)</span></td>
              <td>{t.papers}/{imp.paperCount}</td>
              <td><div className="bar"><i style={{ width: `${t.coverage * 100}%` }} /></div></td>
              <td>{t.markShare}%</td>
              <td><span className={`badge ${t.importance === "Very high" ? "b-gold" : ""}`}>{t.importance}</span></td>
              <td className="muted">{t.lastSeen}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Top 10 questions</h2>
      <p className="muted">Ranked by how many papers asked them (including reworded repeats), their marks, and whether they appeared in the two latest papers.</p>
      <ol>
        {imp.top10.map((r) => {
          const [pid, qid] = r.rep.split("#");
          return (
            <li key={r.rep} style={{ marginBottom: ".6em" }}>
              <Link href={`/s/${s}/paper/${pid}/#${encodeURIComponent(qid)}`}>{r.text}</Link>
              <div className="muted">
                <span className="badge b-gold">asked {r.frequency}×</span><span className="badge">{r.marks} marks</span>
                <span className="badge">{topicTitle(s, r.topic)}</span> last seen {r.lastSeen} · in {r.papers.map((p) => p.slice(7)).join(", ")}
              </div>
            </li>
          );
        })}
      </ol>

      {imp.topObjective?.length > 0 && (
        <>
          <h2>Most repeated objective questions</h2>
          <ol>
            {imp.topObjective.map((r) => {
              const [pid, qid] = r.rep.split("#");
              return <li key={r.rep}><Link href={`/s/${s}/paper/${pid}/#${encodeURIComponent(qid)}`}>{r.text.split("\n")[0]}</Link> <span className="badge b-gold">{r.frequency}×</span></li>;
            })}
          </ol>
        </>
      )}

      <h2>Past papers</h2>
      <div className="grid">
        {ps.map((p) => (
          <Link key={p.id} href={`/s/${s}/paper/${p.id}/`} className="card" style={{ color: "inherit", textDecoration: "none" }}>
            <h3>{p.siteLabel || p.date}</h3>
            <div className="muted">{p.course}</div>
            <div className="muted">{p.questions.length} questions · {p.fullMarks ?? "?"} marks</div>
            {p.duplicateOf && <span className="badge b-warn">duplicate of {p.duplicateOf.slice(7)}</span>}
            {(p.notes || []).some((n) => /missing|partial/i.test(n)) && <span className="badge b-bad">incomplete scan</span>}
          </Link>
        ))}
      </div>
    </>
  );
}
