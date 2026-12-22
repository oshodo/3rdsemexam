"use client";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export const MD = ({ children }) => <ReactMarkdown remarkPlugins={[remarkGfm]}>{children || ""}</ReactMarkdown>;

export function StatusBadges({ b }) {
  return (
    <>
      {b.noOfficialKey && <span className="badge b-warn" title="No official answer key is published for this paper">no official key</span>}
      {b.confidence === "medium" && <span className="badge b-warn">medium confidence</span>}
      {b.status === "ai-generated-self-checked" && <span className="badge b-ok" title="Worked answer recomputed and checked">self-checked</span>}
      {b.status === "ai-generated-unverified" && !b.noOfficialKey && <span className="badge" title="AI-generated model answer, not an official marking scheme">AI model answer</span>}
      {!b.answer && <span className="badge b-bad">no answer yet</span>}
    </>
  );
}

function Table({ t }) {
  return (
    <table style={{ margin: ".4em 0" }}>
      {t.caption && <caption className="muted" style={{ textAlign: "left" }}>{t.caption}</caption>}
      <thead><tr>{t.headers.map((h, i) => <th key={i}>{h}</th>)}</tr></thead>
      <tbody>{t.rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody>
    </table>
  );
}

// b = bundle from lib/data; showSource = show paper label; open = answer expanded
export default function Question({ b, showSource = false, open = false, hideAnswer = false, label }) {
  return (
    <div className="q" id={b.qid}>
      <div className="head">
        <span className="num">{label || b.qid}</span>
        <span className="badge b-gold">{b.marks} mark{b.marks === 1 ? "" : "s"}</span>
        {showSource && <span className="badge">{b.paperLabel}</span>}
        {!hideAnswer && <StatusBadges b={b} />}
      </div>
      {b.caseText && <details><summary className="muted">Case study</summary><div className="case">{b.caseText}</div></details>}
      <div style={{ whiteSpace: "pre-wrap" }}>{b.text}</div>
      {b.items && <ul>{b.items.map((x, i) => <li key={i}>{typeof x === "string" ? x : JSON.stringify(x)}</li>)}</ul>}
      {b.table && <Table t={b.table} />}
      {b.code && <pre>{b.code}</pre>}
      {b.figure && <div className="muted">🖼 {typeof b.figure === "string" ? b.figure : JSON.stringify(b.figure)}</div>}
      {b.options && (
        <ol type="A" className="opts">
          {b.options.map((o, i) => <li key={i} className={open && b.choice === String.fromCharCode(65 + i) ? "right" : ""}>{o}</li>)}
        </ol>
      )}
      {b.type === "tf" && <div className="muted">True / False</div>}
      {!hideAnswer && b.answer && (
        <details className="ans" open={open}>
          <summary>Model answer{b.sameAs ? " (same question as an earlier paper)" : ""}</summary>
          <MD>{b.answer}</MD>
        </details>
      )}
    </div>
  );
}
