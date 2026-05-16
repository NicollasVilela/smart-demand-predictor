from fastapi import FastAPI
from api.routes.predict import router

app = FastAPI(
    title="API Machine Learning",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def health_check():
    return {"status": "online"}
