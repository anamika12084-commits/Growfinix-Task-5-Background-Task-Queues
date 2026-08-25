from fastapi import FastAPI
from tasks import process_video

app = FastAPI(title="Growfinix Task 5 - Background Task Queue")


@app.get("/")
def home():
    return {"message": "Growfinix Task 5 API is running"}


@app.post("/process-video")
def start_video_processing():
    task = process_video.delay()

    return {
        "message": "Processing started",
        "task_id": task.id
    }