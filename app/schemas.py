from pydantic import BaseModel, Field

class RecipeCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    ingredients: list[str]
    recipe : str = Field(min_length=1, max_length = 1000)
    preparation_time: int = Field(gt=0)
    difficulty: str = Field(min_length=1, max_length=20)

class Recipe(RecipeCreate):
    id: int