import Link from "next/link";
import SubjectTabs from "../../../../components/Tabs";
import { db, bundle, papersOf, subjectName } from "../../../../lib/data";
import Mock from "../../../../components/Mock";

export function generateStaticParams() { return db().subjects.map((subject) => ({ subject })); }

export default async function MockPage({ params }) {
  const { subject: s } = await params;
  const imp = db().importance[s];
  const real = papersOf(s).filter((p) => !p.duplicateOf);
  // template = latest paper whose printed marks are complete (incomplete scans are skipped)
  const complete = real.filter((p) => !p.fullMarks || p.questions.reduce((n, q) => n + q.marks, 0) >= p.fullMarks);
  const tpl = (complete.length ? complete : real).at(-1);
  // group id per question, so one mock never contains the same (or a reworded) question twice
  const groupOf = {};
  imp.groups.forEach((g, i) => g.members.forEach((m) => { groupOf[m] = i; }));
  const pool = real.flatMap((p) => p.questions.map((q) => {
    const b = bundle(`${p.id}#${q.qid}`);
    return { ...b, group: groupOf[b.key] ?? b.key };
  }));
  const slots = tpl.questions.map((q) => ({ qid: q.qid, marks: q.marks, type: q.type || "written", section: q.section || null,
    topic: db().chapters[s].byQuestion[`${tpl.id}#${q.qid}`] }));
  return (
    <>
      <div className="muted"><Link href={`/s/${s}/`}>{s.toUpperCase()} · {subjectName(s)}</Link></div>
      <h1>Mock test</h1>
      <SubjectTabs s={s} />
      <p className="muted">
        Every question below is a <b>real past-paper question</b>. The test follows the structure of the{" "}
        <Link href={`/s/${s}/paper/${tpl.id}/`}>{tpl.siteLabel || tpl.date}</Link> paper ({slots.length} questions,
        {" "}{tpl.fullMarks ?? slots.reduce((n, x) => n + x.marks, 0)} marks{tpl.duration ? `, ${tpl.duration}` : ""}). Each slot is filled with
        a question of the same type and marks from another paper, preferring the same topic. No question is invented.
      </p>
      {(tpl.sections || []).some((x) => x.choose) && <div className="notice">The original paper lets you choose some questions; answer as instructed in each section.</div>}
      <Mock subject={s} slots={slots} pool={pool} sections={tpl.sections || []} templateId={tpl.id} />
    </>
  );
}
