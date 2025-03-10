import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Fonction pour analyser le top 5

def display_analyze_top_5(df):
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
    
    yearly_averages = []
    
    for year, tab in zip(top_songs.keys(), tabs):
        with tab:
            filtered_df = df.drop_duplicates(subset=["track_name", "track_artist"])
            filtered_df = filtered_df[filtered_df[['track_name', 'track_artist']].apply(tuple, axis=1).isin(top_songs[year])]
            ranking_order = {song[0]: idx + 1 for idx, song in enumerate(top_songs[year])}
            filtered_df["Ranking"] = filtered_df["track_name"].map(ranking_order)
            filtered_df_sorted = filtered_df.sort_values(by="Ranking").reset_index(drop=True)
            
            st.write(f"### 🌍 Top 5 Global {year}")
            st.dataframe(filtered_df_sorted[['Ranking', 'track_name', 'track_artist', 'tempo', 'energy', 'loudness', 'danceability']])
            
            mean_values = filtered_df_sorted[['energy', 'danceability', 'tempo']].mean()
            
            for col in ["energy", "tempo", "danceability"]:
                if st.checkbox(f"Show average {col.capitalize()}", key=f"{col}_{year}"):
                    st.write(f"Average {col} for {year}: {mean_values[col]:.2f}")
            
            yearly_averages.append({"year": int(year), **mean_values.to_dict()})
    
    averages_df = pd.DataFrame(yearly_averages)
    plot_evolution(averages_df)
    plot_tempo_evolution(averages_df)

def plot_evolution(averages_df):
    fig = px.line(
        averages_df.sort_values(by="year"), x="year", y=["energy", "danceability"],
        title="Evolution of Energy and Danceability", markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

def plot_tempo_evolution(averages_df):
    fig = px.line(
        averages_df.sort_values(by="year"), x="year", y="tempo",
        title="Evolution of Tempo (BPM)", markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

def display_analyze_by_genre(df):
    st.subheader("🎶 Genre-Based Analysis")
    genres = ["pop", "rock", "edm", "rap", "latin", "r&b"]
    genre_tabs = st.tabs([g.capitalize() for g in genres])
    
    for genre, tab in zip(genres, genre_tabs):
        with tab:
            genre_data = df[df["playlist_genre"] == genre]
            mean_values = genre_data[['energy', 'tempo', 'loudness', 'danceability']].mean()
            st.dataframe(pd.DataFrame(mean_values).T)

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
    st.title("📊 Audio Characteristics Analysis")
    analysis_choice = st.selectbox("Choose an option:", ["Genre Analysis", "Top 5 Analysis", "Visualizations"])
    
    if analysis_choice == "Genre Analysis":
        display_analyze_by_genre(df)
    elif analysis_choice == "Top 5 Analysis":
        display_analyze_top_5(df)
    elif analysis_choice == "Visualizations":
        plot_genre_distribution(df)