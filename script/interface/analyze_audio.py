import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

from functions.data_processing import load_data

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


def plot_genre_distribution(df):
    """Displays an interactive bar chart of song distribution by genre with a year filter and percentages."""
    st.subheader("🎵 Song Distribution by Genre")
    
    years = [2018, 2019, 2020]
    selected_year = st.selectbox("Choose a year:", years)
    
    df_filtered = df[df["playlist_year"] == selected_year]
    genre_counts = df_filtered["playlist_genre"].value_counts().reset_index()
    genre_counts.columns = ["Genre", "Number of Songs"]
    
    # Calculate percentages
    total_songs = genre_counts["Number of Songs"].sum()
    genre_counts["Percentage"] = (genre_counts["Number of Songs"] / total_songs) * 100
    genre_counts["Label"] = genre_counts.apply(lambda row: f"{row['Genre']} ({row['Percentage']:.1f}%)", axis=1)
    
    fig = px.bar(genre_counts, x="Number of Songs", y="Label", orientation='h',
                 title=f"Song Distribution by Genre in {selected_year}", color="Number of Songs",
                 color_continuous_scale="blues")
    st.plotly_chart(fig)

def display_analyze_audio(df):
    """Displays the audio analysis section with interactive visualizations."""
    st.title("📊 Audio Characteristics Analysis")
    analysis_choice = st.selectbox("Choose an option:", ["Genre Analysis", "Evolution Analysis", "Visualizations"])
    
    if analysis_choice == "Genre Analysis":
        plot_genre_distribution(df)
    elif analysis_choice == "Evolution Analysis":
        plot_song_evolution(df)
    elif analysis_choice == "Visualizations":
        plot_genre_distribution(df)