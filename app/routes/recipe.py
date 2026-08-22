from fastapi import APIRouter, HTTPException
from app.schemas import Recipe, RecipeCreate

router = APIRouter(
    prefix="/recipes",
    tags=["Recipes"]
)

recipes: list[Recipe] = []

@router.get("/", response_model=list[Recipe])
def get_recipes():
    return recipes

@router.post("/", response_model=Recipe, status_code=201)
def create_recipe(recipe: RecipeCreate):
    new_recipe = Recipe(
        id=len(recipes) + 1,
        **recipe.model_dump()
    )

    recipes.append(new_recipe)

    return new_recipe

@router.get("/{recipe_id}", response_model=Recipe)
def get_recipe(recipe_id: int):
    for recipe in recipes:
        if recipe.id == recipe_id:
            return recipe

    raise HTTPException(
        status_code=404,
        detail="Recipe not found"
    )

@router.put("/{recipe_id}", response_model=Recipe)
def put_recipe(recipe_id: int, recipe: RecipeCreate):
    for index, existing_recipe in enumerate(recipes):
        if existing_recipe.id == recipe_id:
            updated_recipe = Recipe(
                id=recipe_id,
                **recipe.model_dump()
            )

            recipes[index] = updated_recipe

            return updated_recipe

    raise HTTPException(
        status_code=404,
        detail="Recipe not found"
    )

@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int):
    for recipe in recipes:
        if recipe.id == recipe_id:
            recipes.remove(recipe)
            return {"message": "Recipe deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Recipe not found"
    )