import Link from "next/link";
import { db, subjectName, papersOf } from "../lib/data";

export default function Home() {
  const { subjects, importance, answers } = db();
  return (
    <>
      <h1>Past papers, model answers &amp; revision</h1>
      <p className="muted">
        Built only from the real past examination papers. Every question links back to the paper it came from.
      </p>
      <div className="grid">
        {subjects.map((s) => {
          const ps = papersOf(s);
          const nq = ps.filter((p) => !p.duplicateOf).reduce((n, p) => n + p.questions.length, 0);
          const top = importance[s]?.topics?.[0];
          return (
            <Link key={s} href={`/s/${s}/`} className="card" style={{ color: "inherit", textDecoration: "none" }}>
              <div className="muted">{s.toUpperCase()}</div>
              <h3>{subjectName(s)}</h3>
              <div><span className="kpi">{importance[s]?.paperCount}</span> papers · {nq} questions</div>
              <div className="muted">{Object.keys(answers[s]).length} answer entries</div>
              {top && <div className="muted" style={{ marginTop: ".4em" }}>Most frequent topic: <b>{top.title}</b></div>}
            </Link>
          );
        })}
      </div>
      <h2>What you can do here</h2>
      <ul>
        <li><b>Papers</b>: read each past paper with a model answer under every question.</li>
        <li><b>Top 10 &amp; topic importance</b>: which questions and topics come up most often, with how often, how many marks and when last seen.</li>
        <li><b>Topic bank</b>: all past questions on one topic in one place.</li>
        <li><b>Revision centre</b>: topics ranked by importance with the key questions to revise, and a checklist saved in your browser.</li>
        <li><b>Mock tests</b>: a practice paper assembled only from real past questions, following the latest paper's structure.</li>
        <li><b>Audit</b>: coverage, verification status and known gaps in the source papers.</li>
      </ul>
    </>
  );
}
