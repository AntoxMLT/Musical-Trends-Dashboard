import streamlit as st
from tools.data_processing import load_data, filter_songs
from interface.explore_top import display_explore_top
from interface.analyze_audio import display_analyze_audio
from interface.analyze_lyrics import display_analyze_lyrics


"""
Set the page configuration for the Streamlit application.

This configuration customizes the appearance of the Streamlit app by:
- Setting the title of the browser tab to "Melodic Explorer".
- Using a musical note emoji ("🎵") as the tab icon.
- Centering all elements of the layout within the page.

Returns:
    None
"""

st.set_page_config(
    page_title ="Melodic Explorer",
    page_icon="🎵",
    layout="centered"
)

def display_explore_dataset():
    """
    Manages the dataset exploration interface, including navigation via a sidebar menu.
    
    This function loads the dataset and provides a sidebar menu allowing users to choose between
    exploring the dataset, analyzing top songs/artists, or analyzing audio features. Based on the
    user's choice, the corresponding display function is called.
    """
    # Load data
    df_songs = load_data("../data/spotify_songs.csv")

    # Sidebar menu
    st.sidebar.header("Menu")
    sidebar_choice = st.sidebar.selectbox(
        "What would you like to do?",
        ["Explore Dataset", "Explore a Top", "Analyze Audio Features", "Analyze Lyrics"],
        index=0  # Home is selected by default
    )

    # Display correct page based on user choice
    if sidebar_choice == "Explore Dataset":
        display_home(df_songs)
    elif sidebar_choice == "Explore a Top":
        display_explore_top()
    elif sidebar_choice == "Analyze Audio Features":
        display_analyze_audio(df_songs)
    elif sidebar_choice =="Analyze Lyrics":
        display_analyze_lyrics(df_songs)
    

def display_home(df):
    """
    Displays the home page with a song search feature and dataset description.
    
    - Allows users to search for songs by name or artist.
    - Provides an overview of dataset variables, explaining key attributes like energy, loudness, tempo, and danceability.
    - Shows the total number of tracks available in the dataset.
    parameters
    ------------
    dataframe
    returns
    ------------
    dataframe[str,float]
    str : track_name, track_artist, track_album_name
    float : energy, loudness, tempo, danceability
    """
    st.title("🎵 Melodic Explorer 🎵")
    st.write(
        "Welcome to the 'Melodic Explorer' music tool. You can search for a song to get details on its musical characteristics."
    )

    # Search box
    search_query = st.text_input("🔍 Enter a song name or an artist:")
    if search_query:
        results = filter_songs(df, search_query)
        if not results.empty:
            st.write(f"### 🎧 Results for '{search_query}'")
            st.dataframe(results[['track_name', 'track_artist', 'track_album_name', 'energy', 'loudness', 'tempo', 'danceability']])
        else:
            st.write("❌ No results found. Please enter a new search.")

    # Dataset description
    st.write("### ℹ️ Description of Musical Variables")
    st.write("- 🎼 **track_name**: Name of the song")
    st.write("- 🎤 **track_artist**: Name of the artist performing the song")
    st.write("- 💿 **track_album_name**: Name of the album")
    st.write("- ⚡ **energy**: Perceived intensity of a song, based on factors like sound volume, dynamics, and instrumental density")
    st.write("- 🔊 **loudness**: Overall sound intensity of a track in decibels (dB)")
    st.write("- 🎵 **tempo**: Speed of the song in beats per minute (BPM), representing its overall rhythm")
    st.write("- 💃 **danceability**: Score between 0 and 1 indicating how well a song is suited for dancing, based on tempo, rhythm stability, and beat regularity")
    st.write("- 🗣️ **lyrics**: lyrics of the song")

    # General dataset info
    st.write("\n**ℹ️ About this tool**")
    num_songs = len(df)
    st.write(f"This explorer contains {num_songs} different tracks from various musical genres.")
