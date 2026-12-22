"use client";
import { useEffect, useMemo, useState } from "react";
import Question, { MD, StatusBadges } from "./Question";

// small seeded RNG so a mock can be reproduced from its number
function rng(seed) { let x = seed >>> 0 || 1; return () => ((x = (x * 1664525 + 1013904223) >>> 0) / 4294967296); }

function assemble(slots, pool, templateId, seed) {
  const r = rng(seed); const used = new Set();
  return slots.map((slot) => {
    const fits = (q, sameTopic, exactMarks) => q.type === slot.type && !used.has(q.group) && q.paperId !== templateId &&
      (!exactMarks || q.marks === slot.marks) && (!sameTopic || q.topic === slot.topic);
    let cands = pool.filter((q) => fits(q, true, true));
    if (!cands.length) cands = pool.filter((q) => fits(q, false, true));
    if (!cands.length) cands = pool.filter((q) => fits(q, true, false));
    if (!cands.length) cands = pool.filter((q) => fits(q, false, false));
    if (!cands.length) cands = pool.filter((q) => q.type === slot.type && !used.has(q.group)); // last resort: allow template paper
    const pick = cands.length ? cands[Math.floor(r() * cands.length)] : null;
    if (pick) used.add(pick.group);
    return { slot, q: pick };
  });
}

export default function Mock({ subject, slots, pool, sections, templateId }) {
  const [seed, setSeed] = useState(1);
  const [answers, setAnswers] = useState({});
  const [submitted, setSubmitted] = useState(false);
  useEffect(() => { setSeed(Math.floor(Math.random() * 1e9)); }, []);
  const test = useMemo(() => assemble(slots, pool, templateId, seed), [slots, pool, templateId, seed]);
  const objective = test.filter((t) => t.q && (t.q.type === "mcq" || t.q.type === "tf"));
  const score = objective.reduce((n, t) => n + (answers[t.slot.qid] && answers[t.slot.qid] === t.q.choice ? t.q.marks : 0), 0);
  const objMarks = objective.reduce((n, t) => n + t.q.marks, 0);
  const restart = () => { setSeed(Math.floor(Math.random() * 1e9)); setAnswers({}); setSubmitted(false); window.scrollTo(0, 0); };
  let lastSec = null;
  return (
    <>
      <div className="card noprint" style={{ display: "flex", gap: ".8rem", alignItems: "center", flexWrap: "wrap", marginBottom: "1rem" }}>
        <span className="muted">Mock #{seed}</span>
        <button className="btn ghost" onClick={restart}>New mock</button>
        <button className="btn ghost" onClick={() => window.print()}>Print</button>
        <span style={{ flex: 1 }} />
        {submitted
          ? <b>Objective score: {score} / {objMarks}</b>
          : <button className="btn" onClick={() => { setSubmitted(true); window.scrollTo(0, 0); }}>Submit &amp; show answers</button>}
      </div>
      {submitted && objMarks > 0 && (
        <div className="notice" style={{ marginBottom: "1rem" }}>
          Objective items are scored against AI-proposed keys (no official key is published). Compare your written answers with the model answers yourself.
        </div>
      )}
      {test.map(({ slot, q }) => {
        const sec = slot.section && sections.find((x) => x.id === slot.section);
        const head = sec && sec.id !== lastSec ? <h2 key={"h" + sec.id}>{sec.title}</h2> : null;
        if (sec) lastSec = sec.id;
        if (!q) return <div key={slot.qid}>{head}<div className="q muted">{slot.qid}: no matching past question available.</div></div>;
        const mine = answers[slot.qid];
        const choices = q.type === "tf" ? [["T", "True"], ["F", "False"]] : (q.options || []).map((o, i) => [String.fromCharCode(65 + i), o]);
        return (
          <div key={slot.qid}>
            {head}
            <Question b={q} label={slot.qid} hideAnswer />
            <div className="muted" style={{ marginTop: "-.6rem", marginBottom: ".4rem" }}>from {q.paperLabel} ({q.qid})</div>
            {choices.length > 0 && (
              <div className="noprint" style={{ display: "flex", gap: "1rem", flexWrap: "wrap", margin: "0 0 .8rem 1rem" }}>
                {choices.map(([v, label]) => (
                  <label key={v} style={{ color: submitted ? (v === q.choice ? "var(--ok)" : v === mine ? "var(--bad)" : undefined) : undefined, fontWeight: submitted && v === q.choice ? 700 : 400 }}>
                    <input type="radio" name={slot.qid} value={v} disabled={submitted} checked={mine === v}
                      onChange={() => setAnswers({ ...answers, [slot.qid]: v })} /> {q.type === "tf" ? label : v}
                  </label>
                ))}
              </div>
            )}
            {submitted && q.answer && (
              <div className="q ans" style={{ borderLeftColor: "var(--ok)", marginTop: "-.4rem" }}>
                <div className="head"><b>Model answer</b><StatusBadges b={q} /></div>
                <MD>{q.answer}</MD>
              </div>
            )}
          </div>
        );
      })}
    </>
  );
}
