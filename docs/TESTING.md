# Testing Guide

## Backend API
- Register a student account.
- Login and receive a JWT token.
- View available courses.
- Open course details.
- Enroll in a course.
- Submit lesson progress.
- Check personal analytics.

## AI Recommendation Service
- Open /health.
- Load course and interaction data using /_load.
- Test /recommend/user.
- Test /recommend/similar.
- Test /recommend/skillgap.

## Frontend
- Open the homepage.
- Browse the course catalog.
- Open a course details page.
- Visit the Skill Gap Analyzer.
- Check responsive layout.

## Expected Results
- User registration and login work.
- Course information is displayed.
- Enrollment and progress are stored.
- Analytics return learning statistics.
- AI service returns course and skill recommendations.

Note: These are manual test cases. Run them against the configured services.
