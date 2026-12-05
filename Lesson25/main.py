
from fastapi import FastAPI, HTTPException
from typing import List

from requests import delete
from uvicorn.protocols.http.httptools_impl import HttpToolsProtocol

import database
import models
from models import Movie, MovieCreate

app = FastAPI()

@app.get('/')
def read_root():
    return {"Message": "Welcome to the movies CRUD API"}

@app.get('/movies/', response_model = List[Movie])
def read_movies():
    return database.read_movies()

@app.get('/movies/{movie_id}', response_model = Movie)
def read_movies(movie_id: int):
    movie = database.read_movie(movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return movie

@app.get('/movies/', response_model = Movie)
def create_movie(movie: MovieCreate):
    movie_id = database.create_movie(movie)
    return models.Movie(id=movie_id, **movie.dict())

@app.post("/movies/", response_model=Movie)
def create_movie(movie: MovieCreate):
    movie_id = database.create_movie(movie)
    return models.Movie(id=movie_id, **movie.dict())

@app.put("/movies/{movie_id}", response_model=Movie)
def update_movie(movie_id: int, movie: MovieCreate):
    updated = database.update_movie(movie_id, movie)
    if not updated:
        raise HTTPException(status_code=404, detail="Movie not found")
    return models.Movie(id=movie_id, **movie.dict())

@app.delete("/movies/{movie_id}", response_model=dict)
def delete_movie(movie_id: int):
    deleted = database.delete_movie(movie_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Movie Not Found")
    return {"message": "Movie deleted successfully"}