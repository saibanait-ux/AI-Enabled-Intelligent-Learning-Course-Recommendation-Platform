🎓 AI-Enabled Intelligent Learning & Course Recommendation Platform

Learn Smarter. Grow Faster. Build Your Future with AI.

An AI-enabled learning platform designed to make online education more personalized, interactive, and career-oriented. The platform helps learners discover relevant courses, track learning progress, identify missing skills, and receive personalized course recommendations.

---

🚀 Project Overview

The AI-Enabled Intelligent Learning & Course Recommendation Platform is a full-stack educational technology project that combines web development, backend APIs, database management, and AI-based recommendation techniques.

It aims to improve the learning experience by helping students find suitable courses based on their interests, existing skills, and learning goals.

The project also includes a learning analytics system to monitor progress and provide insights into the learner's journey.

🎯 Key Features

- AI-Based Course Recommendations: Recommends relevant courses based on learner skills and interests.
- Course Management: Browse courses and explore course information.
- Student Enrollment: Manage course enrollment and learning activities.
- Progress Tracking: Track lesson completion and learning progress.
- Skill-Gap Analysis: Compare current skills with target career skills and identify missing skills.
- Learning Analytics: View course progress and learning performance.
- Interactive Learning: Includes quiz and learning activity concepts.
- Reports & Data Export: Generate learning reports and course-related outputs.

🖥️ Project Screenshots

The following images are included in the root directory of this repository.

1. Project Cover

"Project Cover" (01-project-cover.png)

2. Student Dashboard

"Student Dashboard" (02-student-dashboard.png)

3. AI Course Recommendations

"AI Course Recommendations" (03-ai-course-recommendations.png)

4. Learning Analytics Dashboard

"Learning Analytics" (04-learning-analytics.png)

5. Skill-Gap Analysis

"Skill Gap Analysis" (05-skill-gap-analysis.png)

🧠 How the Platform Works

1. The learner explores the available courses.
2. The platform uses learner skills and interests to identify relevant courses.
3. AI-based recommendation logic suggests suitable learning options.
4. The learner enrolls in courses and tracks progress.
5. The skill-gap module compares existing skills with target skills.
6. Analytics provide insights into learning progress and performance.

🛠️ Technology Stack

Area| Technologies
Frontend| Next.js, React, TypeScript
Backend| NestJS, REST APIs
AI Recommendation| Python, FastAPI, Scikit-learn
Recommendation Technique| TF-IDF, Cosine Similarity
Database| PostgreSQL, Prisma ORM
Data Processing| Python, Pandas
Visualization| Matplotlib
Deployment| Docker, Docker Compose
Version Control| Git, GitHub

📂 Project Structure

AI-Enabled-Intelligent-Learning-Course-Recommendation-Platform/
│
├── apps/
│   ├── api/
│   ├── web/
│   └── reco/
│
├── courses/
├── enrollments/
├── interactions/
├── docs/
│
├── 01-project-cover.png
├── 02-student-dashboard.png
├── 03-ai-course-recommendations.png
├── 04-learning-analytics.png
├── 05-skill-gap-analysis.png
│
├── docker-compose.yml
├── README.md
└── .gitignore

The structure above highlights the main folders and image files visible in the repository.

⚙️ Installation & Setup

Prerequisites

- Node.js and npm
- Python 3.10+
- PostgreSQL
- Docker and Docker Compose
- Git

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

cd AI-Enabled-Intelligent-Learning-Course-Recommendation-Platform

Step 2: Install Dependencies

Install the required dependencies for the frontend, backend, and AI recommendation service according to their respective project folders and configuration files.

For the Python recommendation service:

pip install fastapi uvicorn pandas scikit-learn

Step 3: Configure Environment Variables

Configure the required environment variables for the database, API, authentication, and recommendation service.

Do not upload passwords, API keys, or private secrets to GitHub.

Step 4: Run with Docker

If Docker and the required environment configuration are available:

docker compose up --build

Follow the service URLs and configuration specified in the project documentation.

📊 Expected Project Outputs

The platform is designed to provide:

- Personalized course recommendations.
- Course enrollment information.
- Learning progress records.
- Skill-gap analysis results.
- Learning analytics and visualizations.
- Course and student reports.

💡 AI Recommendation Approach

The recommendation component uses text-based similarity techniques.

TF-IDF: Converts course descriptions and skill-related text into numerical representations.

Cosine Similarity: Measures similarity between learner interests or skills and course information to identify relevant recommendations.

This provides a practical, explainable recommendation approach for an educational project.

🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Full-stack application development.
- REST API design and integration.
- Database management and ORM concepts.
- Python-based AI recommendation techniques.
- Data processing and visualization.
- Authentication and backend architecture.
- Docker-based application setup.
- GitHub project documentation and version control.

🔮 Future Enhancements

- Advanced machine learning recommendation models.
- Personalized learning paths.
- AI-powered learning assistant.
- More interactive quizzes and assessments.
- Real-time notifications.
- Cloud deployment and scalability.
- Advanced student performance analytics.

⚠️ Project Scope

This is an educational and portfolio-oriented implementation. Sample learning data and recommendation logic are used to demonstrate the platform's functionality. The visual images in this README are illustrative project previews and should not be interpreted as verified screenshots of a deployed application.

👨‍💻 Author

Sai Banait

GitHub: "Visit My GitHub Profile" (https://github.com/saibanait-ux)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback.

Learn • Practice • Analyze • Grow 🚀
