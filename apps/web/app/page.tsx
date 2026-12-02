import Navbar from "../components/Navbar";
import CourseCard from "../components/CourseCard";
import { apiRequest } from "../lib/api";

export default async function Home() {
  let courses = [];

  try {
    courses = await apiRequest("/courses");
  } catch {
    courses = [];
  }

  return (
    <>
      <Navbar />

      <main className="container">
        <section className="hero">
          <div>
            <span className="hero-tag">AI-POWERED EDUCATION</span>
            <h1>Learn Smarter.<br />Grow Faster.</h1>
            <p>
              Discover personalized courses and build the skills
              needed for your future career.
            </p>
            <a href="/catalog" className="primary-button">
              Explore Courses →
            </a>
          </div>

          <div className="hero-visual">🚀</div>
        </section>

        <section className="stats">
          <div><strong>AI</strong><span>Smart Recommendations</span></div>
          <div><strong>24/7</strong><span>Flexible Learning</span></div>
          <div><strong>100%</strong><span>Skill Focused</span></div>
        </section>

        <section id="recommendations">
          <h2>Recommended Learning</h2>
          <p className="section-description">
            Explore courses selected for your learning journey.
          </p>

          <div className="course-grid">
            {courses.length > 0 ? (
              courses.map((course: any) => (
                <CourseCard key={course.id} course={course} />
              ))
            ) : (
              <p>
                Courses will appear here once the backend is connected
                and sample data is loaded.
              </p>
            )}
          </div>
        </section>
      </main>
    </>
  );
}
