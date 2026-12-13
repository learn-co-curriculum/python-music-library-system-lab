
from typing import ClassVar


class Song:
    count: ClassVar[int] = 0
    genres: ClassVar[list[str]] = []
    artists: ClassVar[list[str]] = []
    genre_count: ClassVar[dict[str, int]] = {}
    artist_count: ClassVar[dict[str, int]] = {}
    artists_count: ClassVar[dict[str, int]] = artist_count
    songs: ClassVar[list["Song"]] = []

    def __init__(self, name: str, artist: str, genre: str):
        self.name = name
        self.artist = artist
        self.genre = genre

        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)
        Song.songs.append(self)

    @classmethod
    def add_song_to_count(cls):
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1

    @classmethod
    def all_songs(cls):
        return tuple(cls.songs)

    def __repr__(self):
        return (
            f"Song(name={self.name!r}, "
            f"artist={self.artist!r}, "
            f"genre={self.genre!r})"
        )

