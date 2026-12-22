import Link from "next/link";
import { db, paper, bundle, subjectName } from "../../../../../lib/data";
import Question from "../../../../../components/Question";

export function generateStaticParams() {
  return db().papers.map((p) => ({ subject: p.subject, id: p.id }));
}

export default async function PaperPage({ params }) {
  const { subject: s, id } = await params;
  const p = paper(id);
  const sections = p.sections || [];
  let lastSec = null;
  return (
    <>
      <div className="muted"><Link href={`/s/${s}/`}>{s.toUpperCase()} · {subjectName(s)}</Link></div>
      <h1>{p.siteLabel || p.date}</h1>
      <div className="card">
        <div><b>{p.course}</b></div>
        <div className="muted">{p.header}</div>
        <div className="muted">Date {p.date} · {p.time} · {p.duration} · Full marks {p.fullMarks ?? "?"}</div>
        {(p.instructions || []).length > 0 && <ul>{p.instructions.map((x, i) => <li key={i}>{x}</li>)}</ul>}
        {(p.notes || []).length > 0 && (
          <details><summary className="muted">Transcription notes ({p.notes.length})</summary><ul className="muted">{p.notes.map((x, i) => <li key={i}>{x}</li>)}</ul></details>
        )}
        {p.duplicateOf && <div className="notice">This file duplicates <Link href={`/s/${s}/paper/${p.duplicateOf}/`}>{p.duplicateOf}</Link>.</div>}
      </div>
      {p.questions.map((q) => {
        const b = bundle(`${p.id}#${q.qid}`);
        const sec = q.section && sections.find((x) => x.id === q.section);
        const head = sec && sec.id !== lastSec ? <h2 key={"h" + sec.id}>{sec.title}</h2> : null;
        if (sec) lastSec = sec.id;
        return <div key={q.qid}>{head}<Question b={b} /></div>;
      })}
    </>
  );
}
