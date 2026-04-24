from fastapi import APIRouter, UploadFile, File

router = APIRouter(tags = ["Resume"])

@router.get("/upload_resume")
async def upload_resume(file: UploadFile = File(...)):
    contents = await file.read()
    
    #Saving the file:
    with open(f"uploads/{file.filename}", "wb") as f:
        f.write(contents)

    #Call resumeparser
    return {
        "message": "Resume uploaded sucessfully", 
        "filename": file.filename
    }

# TODO (Person 6 - Resume Parser):
# Expected function:
# parse_resume(file) -> {
#     "skills": [...],
#     "experience": "...",
#     "education": "..."
# }