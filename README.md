# Music Library System

## Description

The Music Library System is a Python project that uses object-oriented programming to manage song information and maintain statistics about a music collection.

It uses a `Song` class with instance attributes and class attributes to track individual songs and shared music library statistics.

## Features

- Create song objects with a name, artist, and genre.
- Track the total number of songs created.
- Maintain a list of unique artists.
- Maintain a list of unique genres.
- Count the number of songs belonging to each genre.
- Count the number of songs created by each artist.

## Technologies Used

- Python 3
- Pipenv
- Pytest

## Project Structure

```text
python-music-library-system-lab/
├── lib/
│   ├── song.py
│   └── testing/
│       ├── song_test.py
│       └── conftest.py
├── Pipfile
├── Pipfile.lock
├── pytest.ini
├── .gitignore
└── README.md
```

## Song Class

The `Song` class is implemented in `lib/song.py`.

### Instance Attributes

Each song object has:

- `name`: The song title.
- `artist`: The artist who created the song.
- `genre`: The song's musical genre.

### Class Attributes

The class maintains shared statistics:

- `count`: Total number of songs.
- `genres`: List of unique genres.
- `artists`: List of unique artists.
- `genre_count`: Dictionary containing the number of songs per genre.
- `artist_count`: Dictionary containing the number of songs per artist.

### Class Methods

The class uses class methods to update its shared statistics whenever a new song is created.

- `add_song_to_count()`
- `add_to_genres(genre)`
- `add_to_artists(artist)`
- `add_to_genre_count(genre)`
- `add_to_artist_count(artist)`

## Installation

Clone your fork of the repository and navigate into the project directory.

Install the dependencies:

```bash
pipenv --python /usr/bin/python3
pipenv install --dev
```

## Usage

Import the `Song` class and create song objects:

```python
from song import Song

song1 = Song("99 Problems", "Jay Z", "Rap")
song2 = Song("Halo", "Beyonce", "Pop")

print(song1.name)
print(Song.count)
print(Song.genres)
print(Song.artists)
print(Song.genre_count)
print(Song.artist_count)
```

## Running Tests

Run the automated tests with:

```bash
pipenv run pytest -v
```

All six provided tests passed during development.

## Project Screenshot

Add a screenshot of the completed implementation or successful test results here.

![Music Library System test results](screenshots/music-library-tests.png)

## Author

Moringa School Python Programming Lab
