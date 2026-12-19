
class Song:
    """A song in the music library, with library-wide statistics."""

    # Class attributes are shared by every Song object
    count = 0           # total number of songs created
    genres = []         # unique genres
    artists = []        # unique artists
    genre_count = {}    # songs per genre, e.g. {"Rap": 5, "Rock": 1}
    artists_count = {}  # songs per artist, e.g. {"Beyonce": 17}
    artist_count = {}   # compatibility alias used by the lab tests

    def __init__(self, name, artist, genre):
        # Instance attributes belong to this song only
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the library statistics whenever a song is created
        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total number of songs by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Store the genre if it is new (no duplicates)."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Store the artist if they are new (no duplicates)."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Add 1 to the genre's total, starting from 0 if it is new."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Add 1 to the artist's total, starting from 0 if they are new."""
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1


# Demo: runs only when this file is executed directly, not when imported
if __name__ == "__main__":
    Song("99 Problems", "Jay-Z", "Rap")
    Song("Halo", "Beyonce", "Pop")
    Song("Empire State of Mind", "Jay-Z", "Rap")

    print("Total songs:", Song.count)
    print("Genres:", Song.genres)
    print("Artists:", Song.artists)
    print("Songs per genre:", Song.genre_count)
    print("Songs per artist:", Song.artists_count)