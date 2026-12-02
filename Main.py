import os
import json
import pandas as pd
import matplotlib.pyplot as plt

from datetime import datetime
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================================
# AI-ENABLED INTELLIGENT LEARNING PLATFORM
# ==========================================

PROJECT = "AI-Enabled Intelligent Learning Platform"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ==========================================
# SAMPLE COURSE DATABASE
# ==========================================

courses = [
    {
        "id": 1,
        "title": "Python Programming",
        "category": "Programming",
        "level": "Beginner",
        "skills": "Python Programming Coding Logic",
        "description": "Learn Python programming, variables, loops, functions and coding."
    },
    {
        "id": 2,
        "title": "Data Science with Python",
        "category": "Data Science",
        "level": "Intermediate",
        "skills": "Python Pandas NumPy Data Analysis Statistics",
        "description": "Learn data science, data analysis and statistical techniques."
    },
    {
        "id": 3,
        "title": "Machine Learning Fundamentals",
        "category": "Artificial Intelligence",
        "level": "Intermediate",
        "skills": "Python Machine Learning AI Statistics",
        "description": "Understand machine learning algorithms and artificial intelligence."
    },
    {
        "id": 4,
        "title": "Web Development",
        "category": "Development",
        "level": "Beginner",
        "skills": "HTML CSS JavaScript Web Development",
        "description": "Build responsive websites using HTML CSS and JavaScript."
    },
    {
        "id": 5,
        "title": "SQL and Database Management",
        "category": "Database",
        "level": "Beginner",
        "skills": "SQL Database PostgreSQL Data Management",
        "description": "Learn SQL queries relational databases and database management."
    },
    {
        "id": 6,
        "title": "Deep Learning and Neural Networks",
        "category": "Artificial Intelligence",
        "level": "Advanced",
        "skills": "Python Deep Learning Neural Networks AI",
        "description": "Explore neural networks deep learning and AI applications."
    },
    {
        "id": 7,
        "title": "Data Visualization",
        "category": "Data Science",
        "level": "Beginner",
        "skills": "Python Matplotlib Pandas Visualization",
        "description": "Create charts dashboards and visual reports using Python."
    }
]

# ==========================================
# SAMPLE QUIZ
# ==========================================

quiz = [
    {
        "question": "Which language is used in this project?",
        "options": ["Java", "Python", "C++", "PHP"],
        "answer": 1
    },
    {
        "question": "Which library supports data analysis?",
        "options": ["Pandas", "Turtle", "Random", "OS"],
        "answer": 0
    },
    {
        "question": "What does AI stand for?",
        "options": [
            "Automatic Internet",
            "Artificial Intelligence",
            "Advanced Input",
            "Applied Information"
        ],
        "answer": 1
    }
]

# ==========================================
# STUDENT DATA
# ==========================================

student = {
    "name": "Demo Student",
    "skills": ["Python", "SQL"],
    "target_skills": [
        "Python",
        "SQL",
        "Machine Learning",
        "Statistics",
        "Data Visualization"
    ],
    "enrolled": [],
    "progress": {}
}

# ==========================================
# AI RECOMMENDATION ENGINE
# ==========================================

def recommend_courses():
    print("\nAI COURSE RECOMMENDATIONS")
    print("-" * 45)

    documents = [
        c["title"] + " " + c["skills"] + " " + c["description"]
        for c in courses
    ]

    student_profile = " ".join(student["skills"])

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(documents + [student_profile])

    similarity = cosine_similarity(
        matrix[-1],
        matrix[:-1]
    )[0]

    ranked = sorted(
        zip(courses, similarity),
        key=lambda x: x[1],
        reverse=True
    )

    for course, score in ranked[:5]:
        print(
            f'{course["title"]} '
            f'| Match Score: {score * 100:.1f}%'
        )

    return ranked

# ==========================================
# COURSE CATALOG
# ==========================================

def show_courses():
    print("\nAVAILABLE COURSES")
    print("-" * 55)

    for c in courses:
        print(
            f'{c["id"]}. {c["title"]} '
            f'| {c["category"]} '
            f'| {c["level"]}'
        )

# ==========================================
# COURSE SEARCH
# ==========================================

def search_courses():
    keyword = input("\nEnter course or skill to search: ").lower()

    results = [
        c for c in courses
        if keyword in (
            c["title"] + " " +
            c["category"] + " " +
            c["skills"] + " " +
            c["description"]
        ).lower()
    ]

    if results:
        print("\nSEARCH RESULTS")
        for c in results:
            print(f'{c["id"]}. {c["title"]}')
    else:
        print("No matching courses found.")

# ==========================================
# ENROLLMENT SYSTEM
# ==========================================

def enroll_course():
    show_courses()

    try:
        course_id = int(input("\nEnter course ID to enroll: "))
    except ValueError:
        print("Enter a valid number.")
        return

    selected = next(
        (c for c in courses if c["id"] == course_id),
        None
    )

    if not selected:
        print("Invalid course ID.")
        return

    if course_id in student["enrolled"]:
        print("Already enrolled in this course.")
        return

    student["enrolled"].append(course_id)
    student["progress"][course_id] = 0

    print(f'Successfully enrolled in {selected["title"]}!')

# ==========================================
# LESSON PROGRESS TRACKING
# ==========================================

def update_progress():
    if not student["enrolled"]:
        print("Enroll in a course first.")
        return

    print("\nYOUR ENROLLED COURSES")

    for course_id in student["enrolled"]:
        course = next(c for c in courses if c["id"] == course_id)
        print(
            f'{course_id}. {course["title"]} '
            f'| Progress: {student["progress"][course_id]}%'
        )

    try:
        course_id = int(input("\nEnter course ID: "))
        percentage = int(input("Enter completed percentage (0-100): "))
    except ValueError:
        print("Enter valid numbers.")
        return

    if course_id not in student["enrolled"]:
        print("You are not enrolled in this course.")
        return

    if not 0 <= percentage <= 100:
        print("Percentage must be between 0 and 100.")
        return

    student["progress"][course_id] = percentage

    print("Learning progress updated successfully.")

# ==========================================
# QUIZ SYSTEM
# ==========================================

def take_quiz():
    score = 0

    print("\nKNOWLEDGE ASSESSMENT")
    print("-" * 45)

    for index, question in enumerate(quiz, 1):
        print(f"\n{index}. {question['question']}")

        for option_index, option in enumerate(question["options"], 1):
            print(f"{option_index}. {option}")

        try:
            answer = int(input("Your answer (1-4): "))
        except ValueError:
            answer = 0

        if answer - 1 == question["answer"]:
            score += 1
            print("Correct answer!")
        else:
            print(
                "Incorrect. Correct answer:",
                question["options"][question["answer"]]
            )

    percentage = round((score / len(quiz)) * 100)

    print("\nQUIZ RESULT")
    print(f"Correct Answers: {score}/{len(quiz)}")
    print(f"Score: {percentage}%")

    return percentage

# ==========================================
# SKILL GAP ANALYSIS
# ==========================================

def skill_gap_analysis():
    current = {
        skill.lower() for skill in student["skills"]
    }

    target = {
        skill.lower() for skill in student["target_skills"]
    }

    missing = sorted(target - current)

    coverage = (
        len(current & target) / len(target) * 100
        if target else 0
    )

    print("\nCAREER SKILL GAP ANALYSIS")
    print("-" * 45)

    print("Current Skills:", ", ".join(student["skills"]))
    print("Target Skills:", ", ".join(student["target_skills"]))
    print("Missing Skills:", ", ".join(missing) if missing else "None")
    print(f"Skill Coverage: {coverage:.1f}%")

    if missing:
        print("\nRecommended learning areas:")
        for skill in missing:
            matches = [
                c["title"] for c in courses
                if skill in c["skills"].lower()
            ]
            print(f"- {skill}: {', '.join(matches) if matches else 'Explore related courses'}")

# ==========================================
# LEARNING ANALYTICS
# ==========================================

def show_analytics():
    total = len(student["enrolled"])

    completed = sum(
        1 for value in student["progress"].values()
        if value == 100
    )

    average = (
        sum(student["progress"].values()) / total
        if total else 0
    )

    print("\nSTUDENT LEARNING ANALYTICS")
    print("-" * 45)

    print("Student:", student["name"])
    print("Enrolled Courses:", total)
    print("Completed Courses:", completed)
    print(f"Average Learning Progress: {average:.1f}%")

# ==========================================
# SAVE CSV REPORTS
# ==========================================

def export_reports():
    enrollment_data = []

    for course_id in student["enrolled"]:
        course = next(c for c in courses if c["id"] == course_id)

        enrollment_data.append({
            "Student": student["name"],
            "Course": course["title"],
            "Progress": student["progress"][course_id],
            "Status": (
                "Completed"
                if student["progress"][course_id] == 100
                else "In Progress"
            ),
            "Date": datetime.now().strftime("%Y-%m-%d")
        })

    df = pd.DataFrame(enrollment_data)

    file_path = os.path.join(OUTPUT_DIR, "learning_report.csv")
    df.to_csv(file_path, index=False)

    course_df = pd.DataFrame(courses)
    course_df.to_csv(
        os.path.join(OUTPUT_DIR, "course_catalog.csv"),
        index=False
    )

    print("\nReports saved successfully:")
    print(file_path)
    print("Course catalog CSV saved.")

# ==========================================
# GENERATE CHARTS
# ==========================================

def generate_charts():
    if not student["enrolled"]:
        print("Enroll in courses to generate progress charts.")
        return

    names = []
    values = []

    for course_id in student["enrolled"]:
        course = next(c for c in courses if c["id"] == course_id)
        names.append(course["title"])
        values.append(student["progress"][course_id])

    plt.figure(figsize=(10, 5))
    plt.bar(names, values)
    plt.title("Student Learning Progress")
    plt.xlabel("Courses")
    plt.ylabel("Completion Percentage")
    plt.ylim(0, 100)
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()

    path = os.path.join(OUTPUT_DIR, "learning_progress.png")
    plt.savefig(path)
    plt.close()

    print("Progress chart saved:", path)

# ==========================================
# SAVE STUDENT DATA
# ==========================================

def save_student_data():
    data = {
        "student": student,
        "last_updated": datetime.now().isoformat()
    }

    path = os.path.join(OUTPUT_DIR, "student_data.json")

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Student data saved.")

# ==========================================
# MAIN DASHBOARD
# ==========================================

def main():
    print("=" * 55)
    print(PROJECT.upper())
    print("=" * 55)
    print("Personalized Learning | AI Recommendations")
    print("Skill Gap Analysis | Progress | Analytics")

    while True:
        print("\nMAIN DASHBOARD")
        print("-" * 40)

        print("1. View Course Catalog")
        print("2. Search Courses")
        print("3. AI Course Recommendations")
        print("4. Enroll in Course")
        print("5. Update Learning Progress")
        print("6. Take Knowledge Quiz")
        print("7. Analyze Career Skill Gap")
        print("8. View Learning Analytics")
        print("9. Export Reports")
        print("10. Generate Progress Chart")
        print("11. Save Student Data")
        print("0. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            show_courses()

        elif choice == "2":
            search_courses()

        elif choice == "3":
            recommend_courses()

        elif choice == "4":
            enroll_course()

        elif choice == "5":
            update_progress()

        elif choice == "6":
            take_quiz()

        elif choice == "7":
            skill_gap_analysis()

        elif choice == "8":
            show_analytics()

        elif choice == "9":
            export_reports()

        elif choice == "10":
            generate_charts()

        elif choice == "11":
            save_student_data()

        elif choice == "0":
            save_student_data()
            print("\nThank you for using the Learning Platform!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
    
