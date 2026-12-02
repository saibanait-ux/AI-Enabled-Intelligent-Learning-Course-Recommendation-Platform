import Link from "next/link";
import { apiRequest } from "../../../lib/api";

export default async function CourseDetails({
  params
}: {
  params: { id: string };
}) {
  let course: any = null;

  try {
    course = await apiRequest(`/courses/${params.id}`);
  } catch {
    course = null;
  }

  if (!course) {
    return <main className="container">
      <h1>Course not found</h1>
      <Link href="/catalog">Back to courses</Link>
    </main>;
  }

  return (
    <main className="container">
      <Link href="/catalog">← Back to catalog</Link>

      <section className="hero">
        <p>COURSE DETAILS</p>
        <h1>{course.title}</h1>
        <p>{course.description}</p>
        <p>Level: {course.level}</p>
        <p>Duration: {course.durationHours} hours</p>
        <p>Lessons: {course.lessons?.length || 0}</p>
      </section>

      <h2>Course Curriculum</h2>

      {course.lessons?.map((lesson: any, index: number) => (
        <article className="course-card" key={lesson.id}>
          <h3>{index + 1}. {lesson.title}</h3>
          <p>{lesson.durationMinutes} minutes</p>
          <p>{lesson.content || "Lesson content available soon."}</p>
        </article>
      ))}

      <p>
        Sign in and enroll through the learning API to record your progress.
      </p>
    </main>
  );
}
