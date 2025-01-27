SELECT COUNT(title) FROM movies JOIN ratings ON movie_id = ratings.movie_id WHERE rating == 10;
