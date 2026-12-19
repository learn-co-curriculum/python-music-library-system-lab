from song import Song

Song("99 Problems", "Jay-Z", "Rap")
Song("Halo", "Beyonce", "Pop")
Song("Empire State of Mind", "Jay-Z", "Rap")

print("Total songs:", Song.count)
print("Genres:", Song.genres)
print("Artists:", Song.artists)
print("Genre count:", Song.genre_count)
print("Artists count:", Song.artists_count)