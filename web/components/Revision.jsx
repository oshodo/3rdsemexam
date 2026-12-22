"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import Question from "./Question";

export default function Revision({ subject, topics, paperCount }) {
  const KEY = `examprep-rev-${subject}`;
  const [done, setDone] = useState({});
  useEffect(() => { try { setDone(JSON.parse(localStorage.getItem(KEY) || "{}")); } catch {} }, [KEY]);
  const toggle = (id) => {
    const n = { ...done, [id]: !done[id] };
    setDone(n);
    try { localStorage.setItem(KEY, JSON.stringify(n)); } catch {}
  };
  const count = topics.filter((t) => done[t.id]).length;
  return (
    <>
      <div className="card noprint" style={{ marginBottom: "1rem" }}>
        <b>Progress:</b> {count} / {topics.length} topics revised
        <div className="bar" style={{ marginTop: ".4em" }}><i style={{ width: `${(100 * count) / topics.length}%` }} /></div>
      </div>
      {topics.map((t, i) => (
        <section key={t.id} className="card" style={{ marginBottom: "1rem", opacity: done[t.id] ? 0.6 : 1 }}>
          <div style={{ display: "flex", gap: ".6rem", alignItems: "center", flexWrap: "wrap" }}>
            <input type="checkbox" checked={!!done[t.id]} onChange={() => toggle(t.id)} aria-label="Mark topic revised" />
            <h3 style={{ margin: 0 }}>{i + 1}. {t.title}</h3>
            <span className={`badge ${t.importance === "Very high" ? "b-gold" : ""}`}>{t.importance}</span>
            <span className="muted">in {t.papers}/{paperCount} papers · {t.markShare}% of marks</span>
            <span style={{ flex: 1 }} />
            <Link href={`/s/${subject}/topic/${t.id}/`}>All {t.questions} questions →</Link>
          </div>
          <details style={{ marginTop: ".5rem" }}>
            <summary style={{ cursor: "pointer" }}>Key questions ({t.items.length})</summary>
            {t.items.map((b) => <Question key={b.key} b={b} showSource label={b.frequency > 1 ? `Asked ${b.frequency}×` : "Asked once"} />)}
          </details>
        </section>
      ))}
    </>
  );
}
