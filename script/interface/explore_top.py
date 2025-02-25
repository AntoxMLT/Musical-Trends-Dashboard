import streamlit as st
import pandas as pd


def display_top_artists():
    """Displays the top artists for 2018, 2019, and 2020."""
    st.subheader("🎤 Top Artists")
    tab_2020, tab_2019, tab_2018 = st.tabs(["2020", "2019", "2018"])

    top_artists = {
        "2020": ["Bad Bunny", "Drake", "J Balvin", "Juice WRLD", "The Weeknd"],
        "2019": ["Post Malone", "Billie Eilish", "Ariana Grande", "Ed Sheeran", "Bad Bunny"],
        "2018": ["Drake", "Post Malone", "XXXTENTACION", "J Balvin", "Ed Sheeran"]
    }

    for year, tab in zip(top_artists.keys(), [tab_2020, tab_2019, tab_2018]):
        with tab:
            df_artists = pd.DataFrame(top_artists[year], columns=[f"Top Artists {year}"])
            df_artists.index = df_artists.index + 1
            st.dataframe(df_artists)


def display_top_songs():
    """Displays the top songs for 2018, 2019, and 2020."""
    st.subheader("🎵 Top Songs")
    tab_2020, tab_2019, tab_2018 = st.tabs(["2020", "2019", "2018"])

    top_songs = {
        "2020": ["Blinding Lights - The Weeknd", "Dance Monkey - Tones And I", "The Box - Roddy Ricch",
                 "Roses – Imanbek Remix - SAINt JHN", "Don’t Start Now - Dua Lipa"],
        "2019": ["Señorita - Camila Cabello, Shawn Mendes", "bad guy - Billie Eilish",
                 "Sunflower - Post Malone, Swae Lee", "7 Rings - Ariana Grande",
                 "Old Town Road - Remix - Lil Nas X, Billy Ray Cyrus"],
        "2018": ["God's Plan - Drake", "SAD! - XXXTENTACION", "rockstar (feat. 21Savage) - Post Malone",
                 "Psycho (feat. Ty Dolla $ign) – Post Malone", "In My Feelings – Drake"]
    }

    for year, tab in zip(top_songs.keys(), [tab_2020, tab_2019, tab_2018]):
        with tab:
            df_songs = pd.DataFrame(top_songs[year], columns=[f"Top Songs {year}"])
            df_songs.index = df_songs.index + 1
            st.dataframe(df_songs)


def display_explore_top():
    """Displays the top explorer section and calls the appropriate function based on user choice."""
    st.title("📊 Explore a Top")
    top_choice = st.selectbox("Choose a top:", ["Top Artists", "Top Songs"])

    if top_choice == "Top Artists":
        display_top_artists()
    elif top_choice == "Top Songs":
        display_top_songs()
