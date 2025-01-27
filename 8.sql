SELECT name FROM people JOIN stars ON people.id = stars.person_
id JOIN movies ON stars.movie_id = movies.id WHERE title = "Toy Story";
