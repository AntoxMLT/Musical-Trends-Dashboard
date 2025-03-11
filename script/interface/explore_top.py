import streamlit as st
import pandas as pd
from functions.data_processing import load_data

def display_top_artists():
    """Displays the top artists from the dataset with a year filter."""
    st.subheader("Top Artists")
    df = load_data("../data/spotify_songs.csv")
    years = [2018, 2019, 2020]
    selected_year = st.selectbox("Choose a year:", years)
    df_filtered = df[df["playlist_year"] == selected_year]
    
    top_artists = df_filtered.groupby("track_artist")["track_popularity"].mean().nlargest(5).index.tolist()
    df_artists = pd.DataFrame(top_artists, columns=["Top Artists"])
    df_artists = df_artists.reset_index(drop=True)  # Reset the index
    df_artists.index = df_artists.index + 1  # Start the index at 1

    st.dataframe(df_artists)  # print result

def display_top_songs():
    """Displays the top songs from the dataset with a year filter."""
    st.subheader("Most Popular Songs")
    df = load_data("../data/spotify_songs.csv")
    years = [2018, 2019, 2020]
    selected_year = st.selectbox("Choose a year:", years) 
    df_filtered = df[df["playlist_year"] == selected_year]

    # drop duplicates to avoid repetition
    df_filtered = df_filtered.drop_duplicates(subset=["track_name", "track_artist"])

    # Select only "track_name" and "track_artist" (Popularity column removed)
    top_songs = df_filtered.nlargest(5, "track_popularity")[["track_name", "track_artist"]]
    
    df_songs = top_songs.rename(columns={
        "track_name": "Song",
        "track_artist": "Artist"
    })
    df_songs = df_songs.reset_index(drop=True)  # Reset the index
    df_songs.index = df_songs.index + 1  # Start the index at 1

    st.dataframe(df_songs)  # print result

def display_top_by_genre():
    """Displays the top songs by genre from the dataset with a year filter."""
    st.subheader("Top Songs by Genre")
    df = load_data("../data/spotify_songs.csv")
    df = df.drop_duplicates(subset=["track_name", "track_artist"])

    genres = df["playlist_genre"].unique().tolist()
    selected_genre = st.selectbox("Choose a genre:", genres)
    years = [2018, 2019, 2020]
    selected_year = st.selectbox("Choose a year:", years)
    
    top_songs_by_genre = df[(df["playlist_genre"] == selected_genre) & (df["playlist_year"] == selected_year)]
    top_songs_by_genre = top_songs_by_genre.nlargest(10, "track_popularity")[["track_name", "track_artist"]]
    df_genre_songs = top_songs_by_genre.rename(columns={
        "track_name": "Song",
        "track_artist": "Artist",
        })
    df_genre_songs = df_genre_songs.reset_index(drop=True)  # Reset the index
    df_genre_songs.index = df_genre_songs.index + 1  # Start the index at 1

    st.dataframe(df_genre_songs)  # print result

def display_explore_top():
    """Displays the top explorer section and calls the appropriate function based on user choice."""
    st.title("Explore a Top")
    top_choice = st.selectbox("Choose a top:", ["Top Artists", "Top Songs", "Top Songs by Genre"])
    
    if top_choice == "Top Artists":
        display_top_artists()
    elif top_choice == "Top Songs":
        display_top_songs()
    elif top_choice == "Top Songs by Genre":
        display_top_by_genre()
