# Music Library System

A Python `Song` class for the MusicTech Innovations music library. Each song stores its
name, artist and genre. The class also keeps running totals across all songs.

## Features
- Create a song: `Song("Halo", "Beyonce", "Pop")`
- `Song.count` – total number of songs created
- `Song.genres` – list of unique genres
- `Song.artists` – list of unique artists
- `Song.genre_count` – number of songs per genre, e.g. `{"Rap": 2, "Pop": 1}`
- `Song.artists_count` – number of songs per artist, e.g. `{"Jay-Z": 2, "Beyonce": 1}`

## How It Works
Every new song automatically calls these class methods:
`add_song_to_count`, `add_to_genres`, `add_to_artists`, `add_to_genre_count`, `add_to_artists_count`.

## Setup
    pipenv install
    pipenv shell
    pytest

## Screenshot
![Completed work](images/output.jpg)

## Author
Teryl Ochieng