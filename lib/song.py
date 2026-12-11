
class Song:
    # Class attributes shared by all Song objects
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artists_count = {}

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the music library statistics
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total number of songs
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Store unique genres
        cls.genres.add(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Store unique artists
        cls.artists.add(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Count songs belonging to each genre
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Count songs belonging to each artist
        if artist in cls.artists_count:
            cls.artists_count[artist] += 1
        else:
            cls.artists_count[artist] = 1

