# Python Music Library System

## Project Overview

The Python Music Library System is a simple application built using Python Object-Oriented Programming (OOP).

It uses a `Song` class to create song objects and keep track of information about songs, artists, and genres.

## Features

- Create song objects with a name, artist, and genre.
- Count the total number of songs created.
- Keep track of unique artists.
- Keep track of unique genres.
- Count the number of songs in each genre.
- Count the number of songs by each artist.

## Technologies Used

- Python
- Pytest
- Git and GitHub

## Song Class

The `Song` class contains the following instance attributes:

- `name`
- `artist`
- `genre`

It also contains these class attributes:

- `count`
- `genres`
- `artists`
- `genre_count`
- `artists_count`

### Class Methods

- `add_song_to_count()` – Increases the total number of songs.
- `add_to_genres()` – Adds unique genres.
- `add_to_artists()` – Adds unique artists.
- `add_to_genre_count()` – Tracks songs by genre.
- `add_to_artists_count()` – Tracks songs by artist.

## Project Setup

Clone the repository:

```bash
git clone https://github.com/castrox808/python-music-library-system-lab.git
```

Navigate into the project:

```bash
cd python-music-library-system-lab
```

Install dependencies:

```bash
pipenv install
```

## Running Tests

Run the tests using:

```bash
pipenv run pytest -v
```

## Test Results

All 6 tests are passing.

![Song Class Test Results](screenshots/song-class-tests.png)

## Author

Created by Irvine Gitau