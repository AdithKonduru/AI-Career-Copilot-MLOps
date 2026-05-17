from fastapi import FastAPI, UploadFile, File, Form
from src.rag.pipeline import analyze_resume
from src.monitoring.metrics import REQUEST_COUNT

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Career Copilot Running"}


@app.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    try:

        REQUEST_COUNT.inc()

        contents = await resume.read()

        result = analyze_resume(
            contents,
            job_description
        )

        return {
            "analysis": result
        }

    except Exception as e:

        return {
            "error": str(e)
        }