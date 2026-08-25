# Growfinix Task 5 – Background Task Queues

## Overview

This project demonstrates background task processing using FastAPI, Celery, and Redis.

A video-processing task is sent to a Celery worker so that the FastAPI API can respond immediately while the processing runs in the background.

## Technologies Used

- Python
- FastAPI
- Celery
- Redis
- Uvicorn

## Features

- FastAPI REST API
- Background task processing with Celery
- Redis as message broker and result backend
- Simulated video-processing task
- Asynchronous task execution
- Swagger API documentation

## API Endpoint

### POST `/process-video`

Starts the video-processing task in the background.

Example response:

```json
{
  "message": "Processing started",
  "task_id": "your-task-id"
}

```

## Background Processing

The Celery task simulates heavy video processing using a 10-second delay.

After processing, the Celery worker returns:

```text
Video processing completed successfully.
```

## How to Run

Start the Celery worker:

```bash
celery -A celery_app.celery_app worker --loglevel=info --pool=solo
```

Start FastAPI:

```bash
uvicorn main:app --reload
```

Open Swagger:

```text
http://127.0.0.1:8000/docs
```

Then execute `POST /process-video` to test the background task.