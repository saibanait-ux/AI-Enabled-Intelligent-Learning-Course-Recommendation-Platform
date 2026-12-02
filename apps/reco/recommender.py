from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class CourseRecommender:

    def __init__(self):
        self.courses = []
        self.events = []
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = None

    def load_data(self, courses, events=None):
        self.courses = courses
        self.events = events or []

        documents = []

        for course in self.courses:
            text = " ".join([
                str(course.get("title", "")),
                str(course.get("description", "")),
                " ".join(course.get("skills", [])),
                " ".join(course.get("tags", []))
            ])
            documents.append(text)

        if documents:
            self.matrix = self.vectorizer.fit_transform(documents)
        else:
            self.matrix = None

    def similar_courses(self, course_id, k=5):
        if self.matrix is None:
            return []

        index = next(
            (i for i, c in enumerate(self.courses)
             if c["id"] == course_id),
            None
        )

        if index is None:
            return []

        scores = cosine_similarity(
            self.matrix[index],
            self.matrix
        ).flatten()

        ranked = sorted(
            enumerate(scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            self.courses[i]["id"]
            for i, score in ranked
            if i != index
        ][:k]

    def recommend_user(self, user_id, k=5):
        if self.matrix is None:
            return []

        weights = {
            "VIEW": 1,
            "WISHLIST": 2,
            "ENROLL": 4,
            "START_LESSON": 2,
            "FINISH_LESSON": 5,
            "RATE": 3
        }

        scores = {}

        for event in self.events:
            if event.get("userId") == user_id:
                course_id = event.get("courseId")
                event_type = event.get("event")

                scores[course_id] = (
                    scores.get(course_id, 0)
                    + weights.get(event_type, 0)
                )

        course_index = {
            c["id"]: i for i, c in enumerate(self.courses)
        }

        user_vector = None

        for course_id, weight in scores.items():
            if course_id not in course_index:
                continue

            vector = self.matrix[course_index[course_id]] * weight

            user_vector = (
                vector if user_vector is None
                else user_vector + vector
            )

        if user_vector is None:
            return self.popular_courses(k)

        similarities = cosine_similarity(
            user_vector, self.matrix
        ).flatten()

        ranked = sorted(
            enumerate(similarities),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            self.courses[i]["id"]
            for i, score in ranked
            if self.courses[i]["id"] not in scores
        ][:k]

    def popular_courses(self, k=5):
        counts = {}

        for event in self.events:
            course_id = event.get("courseId")
            counts[course_id] = counts.get(course_id, 0) + 1

        ranked = sorted(
            self.courses,
            key=lambda c: counts.get(c["id"], 0),
            reverse=True
        )

        return [c["id"] for c in ranked[:k]]

    def skill_gap(self, user_skills, target_skills, k=5):
        user_set = {s.strip().lower() for s in user_skills}
        target_set = {s.strip().lower() for s in target_skills}

        missing = sorted(target_set - user_set)

        recommendations = []

        for course in self.courses:
            course_skills = {
                s.strip().lower()
                for s in course.get("skills", [])
            }

            matched = course_skills.intersection(missing)

            if matched:
                recommendations.append({
                    "courseId": course["id"],
                    "title": course["title"],
                    "matchedSkills": sorted(matched)
                })

        recommendations.sort(
            key=lambda item: len(item["matchedSkills"]),
            reverse=True
        )

        return {
            "missingSkills": missing,
            "recommendedCourses": recommendations[:k]
      }
