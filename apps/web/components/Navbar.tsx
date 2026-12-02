import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="navbar">
      <Link href="/" className="brand">
        LearnAI
      </Link>

      <div className="nav-links">
        <Link href="/">Dashboard</Link>
        <Link href="/catalog">Courses</Link>
        <a href="#recommendations">AI Recommendations</a>
      </div>
    </nav>
  );
}
