class Song:
    # Class attributes shared by every Song object
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        # Store information about this individual song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the shared class attributes
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total number of songs
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Keep a unique list of genres
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Keep a unique list of artists
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Count how many songs belong to each genre
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artist_count(cls, artist):
        # Count how many songs belong to each artist
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
