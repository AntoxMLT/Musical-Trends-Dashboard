import streamlit as st
import pandas as pd

def display_analyze_top_5(df):
    """Displays the analysis of top 5 streamed songs for 2018, 2019, and 2020."""
    st.subheader("🌍 Top 5 Analysis")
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
            st.dataframe(filtered_df_sorted[['Ranking', 'track_name', 'track_artist', 'tempo', 'energy', 'loudness', 'danceability']])

            # Show averages
            show_avg_energy = st.checkbox("Show average Energy", key=f"energy_{year}")
            show_avg_tempo = st.checkbox("Show average Tempo", key=f"tempo_{year}")

            if show_avg_energy:
                mean_energy = filtered_df_sorted["energy"].mean()
                st.write(f"Average energy for selected songs in {year}: {mean_energy:.2f}")

            if show_avg_tempo:
                mean_tempo = filtered_df_sorted["tempo"].mean()
                st.write(f"Average tempo for selected songs in {year}: {mean_tempo:.2f}")

def display_analyze_by_genre(df):
    """Displays the analysis of audio features by music genre."""
    st.subheader("🎼 Genre-Based Analysis")
    genre_tabs = st.tabs(["Pop", "Rock", "EDM", "Rap", "Latin", "R&B"])

    genres = ["pop", "rock", "edm", "rap", "latin", "r&b"]

    for genre, tab in zip(genres, genre_tabs):
        with tab:
            genre_data = df[df["playlist_genre"] == genre]
            mean_values = genre_data[['energy', 'tempo', 'loudness', 'danceability']].mean()
            mean_df = pd.DataFrame(mean_values).T

            st.write(f"### Average values for {genre.capitalize()} genre")
            st.dataframe(mean_df)

def display_analyze_audio(df):
    """Displays the audio analysis section and calls the appropriate function based on user choice."""
    st.title("📊 Audio Feature Analysis")
    analysis_choice = st.selectbox("Choose an option:", ["Analyze by Genre", "Analyze Top 5"])

    if analysis_choice == "Analyze Top 5":
        display_analyze_top_5(df)
    elif analysis_choice == "Analyze by Genre":
        display_analyze_by_genre(df)
