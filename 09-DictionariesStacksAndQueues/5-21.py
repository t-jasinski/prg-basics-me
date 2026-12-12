import json

movie = {
    "title": "Interstellar",
    "director": "Christopher Nolan",
    "year": 2014,
    "genre": "Sci-Fi",
    "rating": 9
}

with open("favourite.json", "w") as file:
    json.dump(movie, file, indent=4)