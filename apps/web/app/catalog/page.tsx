import Navbar from "../../components/Navbar";
import CourseCard from "../../components/CourseCard";
import { apiRequest } from "../../lib/api";

export default async function CatalogPage() {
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
        <section className="catalog-header">
          <h1>Explore All Courses</h1>
          <p>Discover new skills and advance your career.</p>
        </section>

        <div className="course-grid">
          {courses.length ? (
            courses.map((course: any) => (
              <CourseCard key={course.id} course={course} />
            ))
          ) : (
            <p>No courses available yet. Please connect the backend.</p>
          )}
        </div>
      </main>
    </>
  );
}
