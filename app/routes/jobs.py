from fastapi import APIRouter

router = APIRouter(tags=["Recommendations"])

@router.get("/recommendations")
def get_recommendations():
    return [
        {
            "job_id": 1,
            "title": "Placeholder Job",
            "match_score": 0.0
        }
    ]

# TODO (DB Team):
# Replace placeholder with real DB query