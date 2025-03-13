import pandas as pd
import os
import streamlit as st

def load_data(file_path):
    """
    Loads the Spotify songs dataset from a CSV file.

    - If the file exists, it reads the dataset into a pandas DataFrame.
    - If the file does not exist, it returns an empty DataFrame.
    - Converts the album release date to datetime format and extracts the release year.

    Parameters:
    file_path (str): Path to the CSV file containing the Spotify songs dataset.

    Returns:
    pd.DataFrame: Processed dataset with an additional 'playlist_year' column or an empty DataFrame if the file does not exist.
    """
    if not os.path.exists(file_path):
        return pd.DataFrame()  # Return an empty DataFrame if file does not exist
    
    df = pd.read_csv(file_path)
    
    # Convert release date to datetime format and extract the release year
    """Load Spotify songs dataset and convert date."""
    file_path = "../data/spotify_songs.csv"
    df = pd.read_csv(file_path)
    
    # Convert date to extract the year
    df["track_album_release_date"] = pd.to_datetime(df["track_album_release_date"], errors='coerce')
    df["playlist_year"] = df["track_album_release_date"].dt.year
    
    return df

def validate_data(df):
    """
    Validates whether the dataset contains valid data.
    
    - Checks if the DataFrame is empty.
    - Displays an error message using Streamlit if no data is found.
    
    Parameters:
    df (pd.DataFrame): The dataset to validate.
    
    Returns:
    bool: True if the dataset is valid, False otherwise.
    """
    if df.empty:
        st.error("❌ No data found. Make sure the CSV file is correct.")
        return False
    return True

def filter_songs(df, search_query):
    """
    Filters the dataset to find songs based on their name or artist.
    
    - Performs a case-insensitive search for the given query in the 'track_name' and 'track_artist' columns.
    - Returns the subset of the dataset that matches the search criteria.
    
    Parameters:
    df (pd.DataFrame): The dataset containing song information.
    search_query (str): The search term for filtering songs.
    
    Returns:
    pd.DataFrame: A filtered dataset containing only matching songs.
    """
    return df[(df['track_name'].str.contains(search_query, case=False, na=False)) |
              (df['track_artist'].str.contains(search_query, case=False, na=False))]
