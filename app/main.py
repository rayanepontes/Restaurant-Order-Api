from fastapi import FastAPI

from app.routes.recipe import router as recipes_router

app = FastAPI(
    title="Recipe Book API",
    description="RESTful API for recipe management",
    version="1.0.0"
)

app.include_router(recipes_router)


@app.get("/")
def root():
    return {"message": "Recipe Book API is running!"}