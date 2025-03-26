import streamlit as st
import pandas as pd
from functions.data_processing import load_data
from interface.constante import years

def display_top_artists():
    """
    Displays the top 5 artists based on average track popularity for a selected year.
    
    The user selects a year from a dropdown menu, and the function filters the dataset
    accordingly. It then computes the top 5 artists with the highest average track popularity.
    The results are displayed in a table format using Streamlit.
    Parameters
    -----------
    dataframe

    Returns
    ------------ 
    dataframe[str]
    str : track_artist
    """
    st.subheader("Top Artists")
    df = load_data("../data/spotify_songs.csv")
    selected_year = st.selectbox("Choose a year:", years)
    df_filtered = df[df["playlist_year"] == selected_year]
    
    top_artists = df_filtered.groupby("track_artist")["track_popularity"].mean().nlargest(5).index.tolist()
    df_artists = pd.DataFrame(top_artists, columns=["Top Artists"])
    df_artists = df_artists.reset_index(drop=True)  # Reset the index
    df_artists.index = df_artists.index + 1  # Start the index at 1

    st.dataframe(df_artists)  # Display results in a table

def display_top_songs():
    """
    Displays the top 5 most popular songs for a selected year.
    
    The user selects a year from a dropdown menu, and the function filters the dataset.
    It then identifies and lists the 5 most popular songs, ensuring there are no duplicate
    song-artist pairs. The final list is displayed as a table.
    Parameters
    -----------
    dataframe

    Returns
    ------------ 
    dataframe[str]
    str :  track_name, track_artist
    """
    st.subheader("Most Popular Songs")
    df = load_data("../data/spotify_songs.csv")
    selected_year = st.selectbox("Choose a year:", years) 
    df_filtered = df[df["playlist_year"] == selected_year]

    # Remove duplicates to avoid repetition
    df_filtered = df_filtered.drop_duplicates(subset=["track_name", "track_artist"])

    # Select the 5 most popular songs
    top_songs = df_filtered.nlargest(5, "track_popularity")[["track_name", "track_artist"]]
    
    df_songs = top_songs.rename(columns={
        "track_name": "Song",
        "track_artist": "Artist"
    })
    df_songs = df_songs.reset_index(drop=True)  # Reset the index
    df_songs.index = df_songs.index + 1  # Start the index at 1

    st.dataframe(df_songs)  # Display results in a table

def display_top_by_genre():
    """
    Displays the top 10 songs within a selected genre and year based on popularity.
    
    The user selects a genre and a year from dropdown menus. The function then filters
    the dataset accordingly and selects the top 10 most popular songs within that genre.
    The final list is displayed in a table.
    Parameters
    -----------
    dataframe

    Returns
    ------------ 
    dataframe[str]
    str : track_name, track_artist
    """
    st.subheader("Top Songs by Genre")
    df = load_data("../data/spotify_songs.csv")
    df = df.drop_duplicates(subset=["track_name", "track_artist"])

    genres = df["playlist_genre"].unique().tolist()
    selected_genre = st.selectbox("Choose a genre:", genres)
    selected_year = st.selectbox("Choose a year:", years)
    
    top_songs_by_genre = df[(df["playlist_genre"] == selected_genre) & (df["playlist_year"] == selected_year)]
    top_songs_by_genre = top_songs_by_genre.nlargest(10, "track_popularity")[["track_name", "track_artist"]]
    df_genre_songs = top_songs_by_genre.rename(columns={
        "track_name": "Song",
        "track_artist": "Artist",
    })
    df_genre_songs = df_genre_songs.reset_index(drop=True)  # Reset the index
    df_genre_songs.index = df_genre_songs.index + 1  # Start the index at 1

    st.dataframe(df_genre_songs)  # Display results in a table

def display_explore_top():
    """
    Displays the top exploration section where users can choose between
    viewing top artists, top songs, or top songs by genre.
    
    The function provides a selection menu that allows users to navigate
    between the different top categories and displays the corresponding results.
    """
    st.title("Explore a Top")
    top_choice = st.selectbox("Choose a top:", ["Top Artists", "Top Songs", "Top Songs by Genre"])
    
    if top_choice == "Top Artists":
        display_top_artists()
    elif top_choice == "Top Songs":
        display_top_songs()
    elif top_choice == "Top Songs by Genre":
        display_top_by_genre()