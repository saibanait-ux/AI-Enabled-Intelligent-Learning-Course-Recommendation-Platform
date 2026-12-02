"use client";

import { useState } from "react";

export default function SkillGapPage() {
  const [current, setCurrent] = useState("Python, SQL");
  const [target, setTarget] = useState("Python, SQL, Machine Learning, Statistics");
  const [result, setResult] = useState<any>(null);

  async function analyze() {
    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_RECO_URL || "http://localhost:8000"}/recommend/skillgap`,
        {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            user_skills: current.split(",").map(x => x.trim()).filter(Boolean),
            target_skills: target.split(",").map(x => x.trim()).filter(Boolean)
          })
        }
      );

      if (!response.ok) throw new Error("Recommendation service unavailable");
      setResult(await response.json());
    } catch {
      setResult({ error: "Start the AI recommendation service and try again." });
    }
  }

  return (
    <main className="container">
      <section className="hero">
        <p>AI-POWERED CAREER PLANNING</p>
        <h1>Skill Gap Analyzer</h1>
        <p>Compare your current skills with your career goals.</p>
      </section>

      <section className="course-card">
        <label>Current skills</label>
        <textarea
          value={current}
          onChange={e => setCurrent(e.target.value)}
        />

        <label>Target career skills</label>
        <textarea
          value={target}
          onChange={e => setTarget(e.target.value)}
        />

        <button onClick={analyze}>Analyze Skill Gap</button>
      </section>

      {result && (
        <section className="course-card">
          <h2>Analysis Result</h2>
          {result.error ? (
            <p>{result.error}</p>
          ) : (
            <>
              <p>Missing skills: {result.missing_skills?.join(", ") || "None"}</p>
              <p>Skill coverage: {result.coverage_percentage}%</p>
            </>
          )}
        </section>
      )}
    </main>
  );
}
