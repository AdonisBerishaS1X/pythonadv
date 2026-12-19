from turtledemo.sorting_animate import instructions1

from deg import result
from fastapi import APIRouter, HTTPException
from typing import List
from database import get_db_conn
from pandas import describe_option
from unicodedata import category

from models.recipe import Recipe, RecipeCreate

router = APIRouter()

def category_exists(category_id: int) -> bool:
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("select 1 from categories where id = ?", (category_id,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

@router.get("/recipes/", response_model=List[Recipe])
def get_recipes(cuisine: str = None, difficulty: str = None):
    conn = get_db_conn()
    cursor = conn.cursor()
    query = "select * from recipes where 1 = 1"
    params = []

    if cuisine:
        query += " and cuisine = ?"
        params.append(cuisine)
    if difficulty:
        query += " and difficulty = ?"
        params.append(difficulty)

    cursor.execute(query, params)
    recipes = cursor.fectall()
    conn.close()
    return [Recipe(id = row[0], name = row[1], description = row[2], ingredients = row[3],
                   instructions = row[4], cuisine = row[5], difficulty = row[6], category_id = row[7]) for row in recipes]

@router.post("/recipes/", response_model=Recipe)
def create_recipe(recipe: RecipeCreate):
    if not category_exists(recipe.category_id):
        raise HTTPException(status_code= 400, detail = "Category doe snot exist")
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute('''"insert into recipes (name, description, ingredients, instructions, cuisine, difficulty, category_id)
                   values(?, ?, ?, ?, ?, ?, ?)''', (recipe.name, recipe.description, recipe.ingredients,
                                                    recipe.instructions, recipe.cuisine, recipe.difficulty, recipe.category_id))

    conn.commit()
    recipe_id = cursor.lastrowid
    conn.close()
    return Recipe(id = recipe, name = recipe.name, description = recipe.description, ingredients = recipe.ingredients,
                  instructions = recipe.instructions, cuisine = recipe.cuisine, )