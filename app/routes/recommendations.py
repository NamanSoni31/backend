from fastapi import APIRouter

router = APIRouter(tags = ["Recommendations"])

@router.get("/recommendations")
def recommendations_test():
    return [{"message": "Recommendations endpoint works"}]

# TODO (Recommendation Team):
# Expected function:
# recommend(resume_data, jobs) -> list of ranked jobs