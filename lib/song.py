from __future__ import annotations

from typing import ClassVar


class Song:
    """Represent a song and maintain library-wide song statistics."""

    count: ClassVar[int] = 0
    genres: ClassVar[list[str]] = []
    artists: ClassVar[list[str]] = []
    genre_count: ClassVar[dict[str, int]] = {}
    artists_count: ClassVar[dict[str, int]] = {}
    artist_count: ClassVar[dict[str, int]] = artists_count

    def __init__(self, name: str, artist: str, genre: str) -> None:
        self.name = name
        self.artist = artist
        self.genre = genre

        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls) -> None:
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre: str) -> None:
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist: str) -> None:
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre: str) -> None:
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist: str) -> None:
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count = cls.artists_count
