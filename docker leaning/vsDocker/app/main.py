import os

import redis
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

queue = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True,
)


class Job(BaseModel):
    task: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/jobs")
def create_job(job: Job):
    queue.rpush("tasks", job.task)
    return {"message": "Task added to queue"}