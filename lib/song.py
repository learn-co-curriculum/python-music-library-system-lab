
class Song:
    # Class attributes shared by all Song objects
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}

    # Keep the plural name as an alias for compatibility
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update library statistics whenever a song is created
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
        # Add unique genres
        cls.genres.add(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Add unique artists
        cls.artists.add(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Count songs in each genre
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        # Count songs by each artist
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1
