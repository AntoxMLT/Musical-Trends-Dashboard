import pytest
import pandas as pd
from script.functions.data_processing import load_data, filter_songs, validate_data

def test_load_data_existing_file():
    """Test that load_data successfully loads an existing CSV file."""
    df = load_data("../data/spotify_songs.csv")  # Ensure this file exists for the test
    assert not df.empty, "The DataFrame should not be empty if the file exists"

def test_load_data_nonexistent_file():
    """Test that load_data returns an empty DataFrame if the file does not exist."""
    df = load_data("data/nonexistent_file.csv")
    assert df.empty, "The DataFrame should be empty for a nonexistent file"

def test_filter_songs_found():
    """Test that filter_songs correctly filters songs based on track name or artist."""
    data = {
        "track_name": ["Song A", "Song B", "Another Song"],
        "track_artist": ["Artist X", "Artist Y", "Artist Z"]
    }
    df = pd.DataFrame(data)

    # Search for "Song A"
    result = filter_songs(df, "Song A")
    assert len(result) == 1
    assert result.iloc[0]["track_name"] == "Song A"

    # Search for "Artist Y"
    result = filter_songs(df, "Artist Y")
    assert len(result) == 1
    assert result.iloc[0]["track_artist"] == "Artist Y"

def test_filter_songs_not_found():
    """Test that filter_songs returns an empty DataFrame when no match is found."""
    data = {
        "track_name": ["Song A", "Song B", "Another Song"],
        "track_artist": ["Artist X", "Artist Y", "Artist Z"]
    }
    df = pd.DataFrame(data)

    result = filter_songs(df, "Nonexistent")
    assert result.empty, "No results should be returned for a non-existent search"

def test_validate_data_non_empty():
    """Test that validate_data returns True for a non-empty DataFrame."""
    data = {"track_name": ["Song A"], "track_artist": ["Artist X"]}
    df = pd.DataFrame(data)
    assert validate_data(df) == True, "Validation should pass for non-empty DataFrame"

def test_validate_data_empty():
    """Test that validate_data returns False for an empty DataFrame."""
    df = pd.DataFrame()
    assert validate_data(df) == False, "Validation should fail for empty DataFrame"
