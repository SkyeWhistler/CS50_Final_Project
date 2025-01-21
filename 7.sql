SELECT AVG(energy) FROM songs WHERE artist_i
d = (SELECT id FROM artists WHERE name = "Drake");
