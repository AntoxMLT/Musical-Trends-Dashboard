import sys
import os

# Add 'script/' to the import path so pytest finds 'modules'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../script")))

import pytest
import pandas as pd
from modules.functions import load_data, filter_songs

def test_load_data_existing_file():
    """Tests that loading works with an existing file."""
    df = load_data("data/spotify_songs.csv")  # Test file should be available
    assert not df.empty, "The DataFrame should not be empty if the file exists"

def test_load_data_nonexistent_file():
    """Tests that the function returns an empty DataFrame if the file does not exist."""
    df = load_data("nonexistent_file.csv")
    assert df.empty, "The DataFrame should be empty if the file does not exist"

def test_filter_songs():
    """Tests that filtering works correctly."""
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

    # Search for a non-existent song
    result = filter_songs(df, "Nonexistent")
    assert result.empty, "No results should be returned for a non-existent search"
