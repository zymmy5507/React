import os
import time

import redis

queue = redis.Redis.from_url(
    os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    decode_responses=True,
)

print("Worker started; waiting for tasks...", flush=True)

while True:
    try:
        item = queue.brpop("tasks", timeout=0)
        print(f"Processed task: {item[1]}", flush=True)
    except redis.exceptions.RedisError:
        print("Redis is not ready; retrying in 2 seconds...", flush=True)
        time.sleep(2)