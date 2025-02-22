import pandas as pd
import os
import streamlit as st

def load_data(file_path):
    """Loads the CSV file containing Spotify songs."""
    if not os.path.exists(file_path):
        st.error(f"❌ File not found: {file_path}")
        return pd.DataFrame()
    return pd.read_csv(file_path)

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
