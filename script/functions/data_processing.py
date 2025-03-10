import pandas as pd
import os
import streamlit as st


def load_data(file_path):
    """Load Spotify songs dataset."""
    file_path = "../data/spotify_songs.csv"
    df = pd.read_csv(file_path)
    
    # Convertir la date en type datetime et extraire l'année
    df["track_album_release_date"] = pd.to_datetime(df["track_album_release_date"], errors='coerce')
    df["playlist_year"] = df["track_album_release_date"].dt.year
    
    return df

def validate_data(df):
    """Checks if the DataFrame contains valid data."""
    if df.empty:
        st.error("❌ No data found. Make sure the CSV file is correct.")
        return False
    return True

def filter_songs(df, search_query):
    """Filters songs based on song name or artist."""
    return df[(df['track_name'].str.contains(search_query, case=False, na=False)) |
              (df['track_artist'].str.contains(search_query, case=False, na=False))]
