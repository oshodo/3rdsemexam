import Link from "next/link";
import { db, bundle, subjectName, topicTitle } from "../../../../../lib/data";
import Question from "../../../../../components/Question";

export function generateStaticParams() {
  const { chapters } = db();
  return Object.entries(chapters).flatMap(([subject, c]) => c.topics.map((t) => ({ subject, topic: t.id })));
}

export default async function TopicPage({ params }) {
  const { subject: s, topic } = await params;
  const imp = db().importance[s];
  const t = imp.topics.find((x) => x.id === topic);
  // one entry per question group (repeats shown once, with all the papers that asked it)
  const groups = imp.groups.filter((g) => g.topic === topic).sort((a, b) => b.frequency - a.frequency || b.marks - a.marks);
  return (
    <>
      <div className="muted"><Link href={`/s/${s}/`}>{s.toUpperCase()} · {subjectName(s)}</Link> · Topic bank</div>
      <h1>{topicTitle(s, topic)}</h1>
      {t && <p className="muted">Asked in {t.papers} of {imp.paperCount} papers · {t.questions} questions · {t.markShare}% of all marks · last seen {t.lastSeen}</p>}
      {groups.map((g) => (
        <div key={g.rep}>
          <Question b={bundle(g.rep)} showSource label={g.frequency > 1 ? `Asked ${g.frequency}×` : "Asked once"} />
          {g.frequency > 1 && <div className="muted" style={{ marginTop: "-.5rem" }}>Also in: {g.members.filter((m) => m !== g.rep).map((m) => m.slice(7)).join(", ")}</div>}
        </div>
      ))}
    </>
  );
}
