import Link from "next/link";
export default function SubjectTabs({ s }) {
  return (
    <div className="tabs noprint">
      <Link href={`/s/${s}/`}>Overview &amp; Top 10</Link>
      <Link href={`/s/${s}/revision/`}>Revision centre</Link>
      <Link href={`/s/${s}/mock/`}>Mock test</Link>
    </div>
  );
}
