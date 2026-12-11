# Music Library System

## Description

The Music Library System is a Python Object-Oriented Programming project that demonstrates the use of classes, class attributes, and class methods.

The application uses a `Song` class to represent individual songs and maintain statistics about a music library.

## Features

- Creates songs with a name, artist, and genre.
- Tracks the total number of songs created.
- Stores all unique artists.
- Stores all unique genres.
- Counts the number of songs belonging to each genre.
- Counts the number of songs created by each artist.

## Class Attributes

The `Song` class contains the following class attributes:

- `count`: Tracks the total number of songs.
- `genres`: Stores unique music genres.
- `artists`: Stores unique artists.
- `genre_count`: Tracks the number of songs in each genre.
- `artist_count`: Tracks the number of songs by each artist.

## Class Methods

The class implements the following methods:

- `add_song_to_count()`: Increases the total song count.
- `add_to_genres()`: Adds unique genres.
- `add_to_artists()`: Adds unique artists.
- `add_to_genre_count()`: Updates the count of songs per genre.
- `add_to_artists_count()`: Updates the count of songs per artist.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Py