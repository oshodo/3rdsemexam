import Link from "next/link";
import SubjectTabs from "../../../../components/Tabs";
import { db, bundle, subjectName } from "../../../../lib/data";
import Revision from "../../../../components/Revision";

export function generateStaticParams() { return db().subjects.map((subject) => ({ subject })); }

export default async function RevisionPage({ params }) {
  const { subject: s } = await params;
  const imp = db().importance[s];
  // for each topic (most important first): its most repeated / highest-mark question groups
  const topics = imp.topics.map((t) => {
    const gs = imp.groups.filter((g) => g.topic === t.id)
      .sort((a, b) => b.frequency - a.frequency || (a.type === "mcq") - (b.type === "mcq") || b.marks - a.marks).slice(0, 5);
    return { ...t, items: gs.map((g) => ({ ...bundle(g.rep), frequency: g.frequency })) };
  });
  return (
    <>
      <div className="muted"><Link href={`/s/${s}/`}>{s.toUpperCase()} · {subjectName(s)}</Link></div>
      <h1>Revision centre</h1>
      <SubjectTabs s={s} />
      <p className="muted">
        Topics are ordered by how often they appear in past papers. For each topic, revise the key questions below
        (most repeated first), then open the topic bank for the rest. Tick topics off as you finish them; your
        progress is saved in this browser only.
      </p>
      <Revision subject={s} topics={topics} paperCount={imp.paperCount} />
    </>
  );
}
