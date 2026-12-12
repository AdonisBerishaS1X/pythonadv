from PIL.GimpGradientFile import curved
from fastapi import APIRouter, HTTPException
from typing import List
from streamlit import status
from models.category import Category, CategoryCreate
from unicodedata import category

router = APIRouter()
@router.get("/categories/", response_model=list[category()])
def read_categories():
   # conn = get_db_com();
    cursor = conn.cursor()
    cursor.ex("'Select.*from Categories'")

