# Music Library System

## Project Overview

The Music Library System is a Python project developed as part of the Inheritance, Class Attributes, and Class Methods lab.

The project uses a `Song` class to represent individual songs and maintain statistics about a music collection. It tracks the total number of songs, unique artists, unique genres, and the number of songs associated with each artist and genre.

## Features

- Create song objects with a name, artist, and genre.
- Automatically count the total number of songs created.
- Maintain a list of unique music genres.
- Maintain a list of unique artists.
- Count songs belonging to each genre.
- Count songs created by each artist.

## Project Structure

```text
python-music-library-system-lab/
├── lib/
│   ├── song.py
│   └── testing/
│       └── song_test.py
├── README.md
├── Pipfile
├── Pipfile.lock
└── pytest.ini
```

## Song Class

The `Song` class is implemented in `lib/song.py`.

### Instance Attributes

Each song object has three attributes:

- `name`: The song title.
- `artist`: The artist responsible for the song.
- `genre`: The music category.

### Class Attributes

The class maintains shared information:

- `count`: Total number of songs.
- `genres`: List of unique genres.
- `artists`: List of unique artists.
- `genre_count`: Dictionary containing the number of songs per genre.
- `artist_count`: Dictionary containing the number of songs per artist.

### Class Methods

The following class methods update the shared statistics whenever a new song is created:

- `add_song_to_count()`
- `add_to_genres(genre)`
- `add_to_artists(artist)`
- `add_to_genre_count(genre)`
- `add_to_artists_count(artist)`

## Installation and Setup

1. Clone your repository:

   ```bash
   git clone git@github.com:VANCE-eng/python-music-library-system-lab.git
   ```

2. Navigate into the project directory:

   ```bash
   cd python-music-library-system-lab
   ```

3. Make sure Python and pytest are installed.

## Running Tests

Run the following command from the project directory:

```bash
pytest
```

The Song class implementation currently passes all six provided tests.

## Screenshot

The following screenshot shows the successful execution of the automated tests.

![Music Library System Tests](music-library-tests.png)

## Technologies Used

- Python
- Pytest
- Git
- GitHub

## Author

VANCE-eng

## Learning Objectives

This project demonstrates practical use of:

- Python classes and objects.
- Instance attributes.
- Class attributes.
- Class methods.
- Dictionaries and lists.
- Automated testing with pytest.
- Git branching and GitHub pull requests.
