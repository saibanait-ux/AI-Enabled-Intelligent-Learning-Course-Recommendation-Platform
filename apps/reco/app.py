from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any

from recommender import CourseRecommender

app = FastAPI(
    title="AI Learning Recommendation Engine",
    version="1.0.0"
)

engine = CourseRecommender()


class LoadRequest(BaseModel):
    courses: List[Dict[str, Any]]
    events: List[Dict[str, Any]] = []


class SkillGapRequest(BaseModel):
    user_skills: List[str]
    target_skills: List[str]
    k: int = 5


@app.get("/")
def home():
    return {
        "message": "AI Learning Recommendation Engine is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "courses_loaded": len(engine.courses)
    }


@app.post("/_load")
def load_data(data: LoadRequest):
    engine.load_data(data.courses, data.events)

    return {
        "message": "Recommendation data loaded",
        "courses": len(engine.courses),
        "events": len(engine.events)
    }


@app.get("/recommend/user")
def recommend_user(user_id: str, k: int = 5):
    if not engine.courses:
        raise HTTPException(503, "Recommendation data not loaded")

    return {
        "items": engine.recommend_user(user_id, max(1, min(k, 20)))
    }


@app.get("/recommend/similar")
def recommend_similar(course_id: str, k: int = 5):
    if not engine.courses:
        raise HTTPException(503, "Recommendation data not loaded")

    return {
        "items": engine.similar_courses(
            course_id, max(1, min(k, 20))
        )
    }


@app.post("/recommend/skillgap")
def recommend_skillgap(data: SkillGapRequest):
    if not engine.courses:
        raise HTTPException(503, "Recommendation data not loaded")

    return engine.skill_gap(
        data.user_skills,
        data.target_skills,
        max(1, min(data.k, 20))
    )
