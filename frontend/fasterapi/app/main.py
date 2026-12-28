from fastapi import FastAPI

app = FastAPI(
    title="FastAPI Learning Project",
    description="Enterprise REST API development",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "message": "User retrieved successfully"
    }
