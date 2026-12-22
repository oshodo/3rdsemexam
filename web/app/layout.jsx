import "./globals.css";
import Link from "next/link";
import { db, subjectName } from "../lib/data";

export const metadata = { title: "ExamPrep — Past Papers & Model Answers", description: "Study platform built from real past examination papers" };

export default function RootLayout({ children }) {
  const { subjects } = db();
  return (
    <html lang="en">
      <body>
        <nav className="top">
          <Link href="/" className="brand">✦ ExamPrep</Link>
          {subjects.map((s) => <Link key={s} href={`/s/${s}/`} title={subjectName(s)}>{s.toUpperCase()}</Link>)}
          <span style={{ flex: 1 }} />
          <Link href="/audit/">Audit</Link>
        </nav>
        <main className="wrap">{children}</main>
        <footer>
          Questions are transcribed from the real past papers. Model answers are AI-generated study aids, not official
          marking schemes. Objective-item keys are AI-proposed where no official key exists.
        </footer>
      </body>
    </html>
  );
}
