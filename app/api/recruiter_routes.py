from fastapi import APIRouter
from app.models.job_request import JobRequest
from app.services.recruiter_pipeline import run_recruiter_matching

router = APIRouter()

@router.post("/match-students")
def match_students(request: JobRequest):

    results = run_recruiter_matching(
        request.job_description,
        request.top_k
    )

    return {
        "total_matches": len(results),
        "matches": results
    }