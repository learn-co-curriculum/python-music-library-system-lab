class Song:
    # Class attributes shared by all song objects
    count = 0
    genres = set()
    artists = set()
    genre_count = {}
    artist_count = {}
    
    def __init__(self, name, artist, genre):
        # Store information about each individual song
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the class statistics whenever a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artist_count(artist)

    @classmethod
    def add_song_to_count(cls):
        # Increase the total number of songs by one
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        # Add the genre to the set 
        cls.genres.add(genre)

    @classmethod
    def add_to_artists(cls, artist):
        # Add the artist to the set
        cls.artists.add(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        # Increase the genre count or create it if it doesn't exist
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artist_count(cls, artist):
        # Increase the artist count or create it if it does't exist
        if artist in cls.artist_count:
            cls.artist_count[artist] += 1
        else:
            cls.artist_count[artist] = 1
