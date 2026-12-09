
favourite_movies = [
    {
        "title": "The Shawshank Redemption",
        "year": 1994,
        "rating": 9.3,
        "description": "A banker sentenced to life in prison forms an unlikely friendship and holds on to hope.",
        "directors": ["Frank Darabont"],
        "writers": ["Stephen King", "Frank Darabont"],
        "actors": ["Tim Robbins", "Morgan Freeman", "Bob Gunton"],
        "genres": ["Drama"]
    },
    {
        "title": "The Godfather",
        "year": 1972,
        "rating": 9.2,
        "description": "The aging patriarch of a powerful crime family transfers control of his empire to his youngest son.",
        "directors": ["Francis Ford Coppola"],
        "writers": ["Mario Puzo", "Francis Ford Coppola"],
        "actors": ["Marlon Brando", "Al Pacino", "James Caan"],
        "genres": ["Crime", "Drama"]
    },
    {
        "title": "The Dark Knight",
        "year": 2008,
        "rating": 9.0,
        "description": "Batman faces the Joker, a criminal mastermind threatening Gotham City.",
        "directors": ["Christopher Nolan"],
        "writers": ["Jonathan Nolan", "Christopher Nolan", "David S. Goyer"],
        "actors": ["Christian Bale", "Heath Ledger", "Aaron Eckhart"],
        "genres": ["Action", "Crime", "Drama"]
    },
    {
        "title": "Pulp Fiction",
        "year": 1994,
        "rating": 8.8,
        "description": "Interwoven stories of criminals, a boxer, and two hitmen unfold in a crime drama.",
        "directors": ["Quentin Tarantino"],
        "writers": ["Quentin Tarantino", "Roger Avary"],
        "actors": ["John Travolta", "Uma Thurman", "Samuel L. Jackson"],
        "genres": ["Crime", "Drama"]
    }
]

print(f"The title of the first movie is:  {favourite_movies[0]["title"]}")
print(f"The release year of the second movie is: {favourite_movies[1]["year"]}")
print(f"The IMDb rating of the third movie is: {favourite_movies[2]["rating"]}")
print(f"The short description of the fourth movie is: {favourite_movies[3]["description"]}")
print(f"The lead director of the first movie is: {favourite_movies[0]["directors"]}")
print(f"The lead writer of the second movie is: {favourite_movies[1]["writers"]}")
print(f"The lead star of the third movie is: {favourite_movies[2]["actors"]}")
print(f"The main genre of the fourth movie is: {favourite_movies[3]["genres"]}")


average_rating = sum(movie["rating"] for movie in favourite_movies) / len(favourite_movies)
current_year = 2026
average_age = sum(current_year - movie["year"] for movie in favourite_movies) / len(favourite_movies)
print("Average IMDb rating:", average_rating)
print("Average movie age:", average_age)