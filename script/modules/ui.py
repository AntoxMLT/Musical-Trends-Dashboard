import streamlit as st
import pandas as pd
from .fonctions import filter_songs

def display_home(df):
    """Displays the home page with song search and detailed information."""
    st.title("🎵 Melodic Explorer 🎵")
    st.write("Welcome to the 'Melodic Explorer' music tool. You can search for a song to get details on its musical characteristics.")

    search_query = st.text_input("🔍 Enter a song name or an artist:")
    if search_query:
        results = filter_songs(df, search_query)
        if not results.empty:
            st.write(f"### 🎧 Results for '{search_query}'")
            st.dataframe(results[['track_name', 'track_artist', 'track_album_name', 'energy', 'loudness', 'tempo', 'danceability']])
        else:
            st.write("❌ No results found.")

    st.write("### ℹ️ Description of Musical Variables")
    st.write("- 🎼 **track_name**: Name of the song")
    st.write("- 🎤 **track_artist**: Name of the artist performing the song")
    st.write("- 💿 **track_album_name**: Name of the album")
    st.write("- ⚡ **energy**: Perceived intensity of a song, based on factors like sound volume, dynamics, and instrumental density")
    st.write("- 🔊 **loudness**: Overall sound intensity of a track in decibels (dB)")
    st.write("- 🎵 **tempo**: Speed of the song in beats per minute (BPM), representing its overall rhythm")
    st.write("- 💃 **danceability**: Score between 0 and 1 indicating how well a song is suited for dancing, based on tempo, rhythm stability, and beat regularity")

    st.write("\n**ℹ️ About this tool**")
    num_songs = len(df)
    st.write(f"This explorer contains {num_songs} different tracks from various musical genres.")

def display_top_explorer(df):
    """Displays the top explorer section."""
    st.title("📊 Explore a Top")
    top_choice = st.selectbox("Choose a top:", ["Top Artists", "Top Songs"])

    if top_choice == "Top Artists":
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

    elif top_choice == "Top Songs":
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




def display_audio_analysis(df):
    """Displays the analysis of audio characteristics."""
    st.title("📊 Audio Feature Analysis")
    analysis_choice = st.selectbox("Choose an option:", ["Analyze by Genre", "Analyze Top 5"])

    if analysis_choice == "Analyze Top 5":
        tabs = st.tabs(["2020", "2019", "2018"])

        top_songs = {
            "2020": [
                ("Blinding Lights", "The Weeknd"),
                ("Dance Monkey", "Tones and I"),
                ("The Box", "Roddy Ricch"),
                ("Roses - Imanbek Remix", "SAINt JHN"),
                ("Don't Start Now", "Dua Lipa")
            ],
            "2019": [
                ("Señorita", "Shawn Mendes"),
                ("bad guy", "Billie Eilish"),
                ("Sunflower - Spider-Man: Into the Spider-Verse", "Post Malone"),
                ("7 rings", "Ariana Grande"),
                ("Old Town Road - Remix", "Lil Nas X")
            ],
            "2018": [
                ("God's Plan", "Drake"),
                ("SAD!", "XXXTENTACION"),
                ("rockstar (feat. 21 Savage)", "Post Malone"),
                ("Psycho (feat. Ty Dolla $ign)", "Post Malone"),
                ("In My Feelings", "Drake")
            ]
        }

        for year, tab in zip(top_songs.keys(), tabs):
            with tab:
                filtered_df = df[
                    df[['track_name', 'track_artist']].apply(tuple, axis=1).isin(top_songs[year])].drop_duplicates(
                    subset=["track_name", "track_artist"])

                # Assign ranking order
                ranking_order = {song[0]: idx + 1 for idx, song in enumerate(top_songs[year])}
                filtered_df["Ranking"] = filtered_df["track_name"].map(ranking_order)

                # Sort and reset index
                filtered_df_sorted = filtered_df.sort_values(by="Ranking").reset_index(drop=True)

                # Display data
                st.write(f"### 🌍 Top 5 Global {year}")
                st.write(f"#### Most streamed songs in {year}")
                st.dataframe(filtered_df_sorted[['Ranking', 'track_name', 'track_artist', 'tempo', 'energy', 'loudness',
                                                 'danceability']])

                # Show averages
                show_avg_energy = st.checkbox("Show average Energy", key=f"energy_{year}")
                show_avg_tempo = st.checkbox("Show average Tempo", key=f"tempo_{year}")

                if show_avg_energy:
                    mean_energy = filtered_df_sorted["energy"].mean()
                    st.write(f"Average energy for selected songs in {year}: {mean_energy:.2f}")

                if show_avg_tempo:
                    mean_tempo = filtered_df_sorted["tempo"].mean()
                    st.write(f"Average tempo for selected songs in {year}: {mean_tempo:.2f}")

    if analysis_choice == "Analyze by Genre":
        genre_tabs = st.tabs(["Pop", "Rock", "EDM", "Rap", "Latin", "R&B"])

        genres = ["pop", "rock", "edm", "rap", "latin", "r&b"]

        for genre, tab in zip(genres, genre_tabs):
            with tab:
                genre_data = df[df["playlist_genre"] == genre]
                mean_values = genre_data[['energy', 'tempo', 'loudness', 'danceability']].mean()
                mean_df = pd.DataFrame(mean_values).T

                st.write(f"### Average values for {genre.capitalize()} genre")
                st.dataframe(mean_df)











