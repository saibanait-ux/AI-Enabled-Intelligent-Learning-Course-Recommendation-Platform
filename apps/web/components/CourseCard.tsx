type Course = {
  id: string;
  title: string;
  subtitle?: string;
  description: string;
  level: string;
  category?: { name: string };
};

export default function CourseCard({ course }: { course: Course }) {
  return (
    <div className="course-card">
      <div className="course-icon">📚</div>

      <span className="level">{course.level}</span>

      <h3>{course.title}</h3>

      <p>{course.subtitle || course.description}</p>

      <p className="category">
        {course.category?.name || "Learning"}
      </p>

      <a href={`/courses/${course.id}`} className="course-button">
        Explore Course →
      </a>
    </div>
  );
}
