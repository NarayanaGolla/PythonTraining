
from fastapi import FastAPI
import redis
import json

app = FastAPI(title="FastAPI Redis Cache Learning")

cache = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


@app.get("/")
def home():
    return {"message": "FastAPI Redis Cache is running"}


@app.get("/redis-health")
def redis_health():
    try:
        cache.ping()
        return {"redis": "connected"}
    except redis.RedisError as exc:
        return {"redis": "disconnected", "error": str(exc)}


@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):

    cache_key = f"employee:{emp_id}"

    # Step 1: Check Redis cache
    cached_data = cache.get(cache_key)

    if cached_data:
        return {
            "source": "cache",
            "data": json.loads(cached_data)
        }

    # Step 2: Simulate database retrieval
    employee = {
        "id": emp_id,
        "name": "Narayana"
    }

    # Step 3: Store data in Redis for 60 seconds
    cache.setex(
        cache_key,
        60,
        json.dumps(employee)
    )

    return {
        "source": "database",
        "data": employee
    }
