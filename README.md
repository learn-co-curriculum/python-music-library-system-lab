# Music Library System

## Description

The Music Library System is a Python project that uses Object-Oriented Programming (OOP) to manage information about songs.

It uses a `Song` class to store song names, artists, and genres. It also uses class attributes and class methods to keep track of songs and collect statistics about artists and genres.

## Features

- Create song objects with a name, artist, and genre.
- Count the total number of songs created.
- Keep track of unique artists.
- Keep track of unique music genres.
- Count how many songs belong to each genre.
- Count how many songs belong to each artist.

## Technologies Used

- Python 3
- Git and GitHub

## Project Structure

```text
python-music-library-system-lab/
├── lib/
│   ├── song.py
│   └── testing/
│       ├── conftest.py
│       └── song_test.py
├── README.md
└── .gitignore
```

## How It Works

The `Song` class has three instance attributes:

- `name`
- `artist`
- `genre`

It also has class attributes that maintain information shared across all song objects:

- `count`
- `genres`
- `artists`
- `genre_count`
- `artist_count`

Whenever a new song is created, the class methods automatically update these statistics.

## Example Usage

```python
from lib.song import Song

song1 = Song("99 Problems", "Jay Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")

print(Song.count)
print(Song.genres)
print(Song.artists)
print(Song.genre_count)
print(Song.artist_count)
```

## Screenshot

![Music Library System Output](screenshots/music-library-output.png)

## Author

Samson Musto



