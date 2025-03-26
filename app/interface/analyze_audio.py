import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from interface.constants import years

def display_analyze_top_5(df):
    """
    Displays an analysis of the top 5 most popular songs for each year (2018-2020).
    
    - Creates tabs for each year (2020, 2019, 2018).
    - Filters the dataset to keep only the most popular unique songs.
    - Displays a ranking of the top 5 songs for each year along with relevant audio features.
    - Calculates and optionally displays the average energy, tempo, and danceability for each year.
    - Generates line charts to visualize the evolution of these audio features over time.
    
    Parameters
    ----------
    dataframe

    Returns
    ----------
    dataframe[int,str, float]
    int : ranking
    str : track_name, track_artist
    float : tempo, energy, loudness danceability
    """
    st.subheader("🌍 Top 5 Analysis")
    tabs = st.tabs(["2020", "2019", "2018"])
    
    yearly_averages = []
    
    for year, tab in zip([2020, 2019, 2018], tabs):
        with tab:
            df_filtered = df[df["playlist_year"] == year]
            df_filtered = df_filtered.drop_duplicates(subset=["track_name", "track_artist"])
            
            top_songs = df_filtered.nlargest(5, "track_popularity")[
                ["track_name", "track_artist", "tempo", "energy", "loudness", "danceability"]
            ]
            
            top_songs = top_songs.reset_index(drop=True)
            top_songs.index = top_songs.index + 1  # Start index at 1
            top_songs.insert(0, "Ranking", top_songs.index)
            
            st.write(f"### 🌍 Top 5 Global {year}")
            st.dataframe(top_songs)
            
            mean_values = top_songs[['energy', 'danceability', 'tempo']].mean()
            
            for col in ["energy", "tempo", "danceability"]:
                if st.checkbox(f"Show average {col.capitalize()}", key=f"{col}_{year}"):
                    st.write(f"Average {col} for {year}: {mean_values[col]:.2f}")
            
            yearly_averages.append({"year": int(year), **mean_values.to_dict()})
    

    # convert into dataframe
    averages_df = pd.DataFrame(yearly_averages)
    plot_evolution(averages_df)
    plot_tempo_evolution(averages_df)

def plot_evolution(averages_df):
    """
    Generates and displays a line chart visualizing the evolution of energy and danceability over the years.
    Parameters
    -------------
     dataframe
    
    Returns
    ---------------
    plot : Evolution of Energy and Danceability
    """
    fig = px.line(
        averages_df.sort_values(by="year"), 
        x="year", 
        y=["energy", "danceability"],
        title="Evolution of Energy and Danceability", 
        markers=True
    )
    fig.update_xaxes(type='category') 
    st.plotly_chart(fig, use_container_width=True)

def plot_tempo_evolution(averages_df):
    """
    Generates and displays a line chart showing how the tempo (BPM) evolved over the years.
    Parameters
    -------------
    dataframe
    
    Returns
    -------------
    plot : Evolution of Tempo (BPM)
    
    """
    
    fig = px.line(
        averages_df.sort_values(by="year"), 
        x="year", 
        y="tempo",
        title="Evolution of Tempo (BPM)", 
        markers=True
    )
    fig.update_xaxes(type='category')  # Forcer les années comme catégories
    st.plotly_chart(fig, use_container_width=True)
    
def display_analyze_by_genre(df):
    """
    Displays an analysis of songs based on their genre.
    
    - Users can select from predefined genres (pop, rock, edm, rap, latin, r&b).
    - Computes and displays average values for energy, tempo, loudness, and danceability for each genre.
    Parameters
    --------------
    dataframe
    
    Returns 
    --------------
    dataframe[float]
    float  : 'energy', 'tempo', 'loudness', 'danceability'
    """
    st.subheader("🎶 Genre-Based Analysis")
    genres = ["pop", "rock", "edm", "rap", "latin", "r&b"]
    genre_tabs = st.tabs([g.capitalize() for g in genres])
    
    for genre, tab in zip(genres, genre_tabs):
        with tab:
            genre_data = df[df["playlist_genre"] == genre]
            mean_values = genre_data[['energy', 'tempo', 'loudness', 'danceability']].mean()
            st.dataframe(pd.DataFrame(mean_values).T)

def display_analyze_duration_by_genre(df):
    """
    Displays an analysis of song duration by genre with a dynamic selection.
    
    - Users can select from predefined genres.
    - Shows a Plotly line chart for the evolution of duration in milliseconds by year.
    """

    genres = df["playlist_genre"].unique()
    
    genre_tabs = st.tabs([g.capitalize() for g in genres])
    
    for genre, tab in zip(genres, genre_tabs):
        with tab:
            genre_data = df[df["playlist_genre"] == genre]
            
            duration_by_year = (
                genre_data.groupby("playlist_year")["duration_ms"].mean().reset_index()
            )
            
            duration_by_year = duration_by_year.rename(
                columns={"playlist_year": "Year", "duration_ms": "duration (in milliseconds)"}
            )
            duration_by_year["Year"] = duration_by_year["Year"].round().astype(int)  # Convertir en entier
            
            fig = px.line(
                duration_by_year,
                x="Year",
                y="duration (in milliseconds)",
                title=f"📈 Evolution of {genre.capitalize()} songs duration",
                labels={"Year": "Year", "duration (in milliseconds)": "Duration in milliseconds"},
                markers=True
            )
            
            st.plotly_chart(fig)

def plot_genre_distribution(df):
    """
    Displays an interactive bar chart showing the distribution of songs by genre for a selected year.
    
    - Users can select a year (2018-2020).
    - The function calculates the number of songs per genre and displays their percentages.
    - A horizontal bar chart is generated to visualize the genre distribution.
    Parameters
    -------------
    dataframe
    
    Returns
    -------------
    plot : 🎵 Song Distribution by Genre
    """
    st.subheader("🎵 Song Distribution by Genre")
    selected_year = st.selectbox("Choose a year:", years)
    
    df_filtered = df[df["playlist_year"] == selected_year]
    genre_counts = df_filtered["playlist_genre"].value_counts().reset_index()
    genre_counts.columns = ["Genre", "Number of Songs"]
    
    total_songs = genre_counts["Number of Songs"].sum()
    genre_counts["Percentage"] = (genre_counts["Number of Songs"] / total_songs) * 100
    genre_counts["Label"] = genre_counts.apply(lambda row: f"{row['Genre']} ({row['Percentage']:.1f}%)", axis=1)
    
    fig = px.bar(genre_counts, x="Number of Songs", y="Label", orientation='h',
                 title=f"Song Distribution by Genre in {selected_year}", color="Number of Songs",
                 color_continuous_scale="blues")
    st.plotly_chart(fig)

def display_analyze_audio(df):
    """
    Main function to display the audio analysis interface.
    
    - Users can choose between different analysis options:
        1. Genre Analysis
        2. Top 5 Song Analysis
        3. Visualizations of genre distribution
    - Calls the corresponding function based on user selection.
    """
    """Displays the audio analyze section and calls the appropriate function based on user choice."""
    st.title("📊 Audio Characteristics Analysis")
    analysis_choice = st.selectbox("Choose an option:", ["Genre Analysis", "Top 5 Analysis", "Song Distribution by Genre"])
    
    if analysis_choice == "Genre Analysis":
        display_analyze_by_genre(df)
        display_analyze_duration_by_genre(df)
    elif analysis_choice == "Top 5 Analysis":
        display_analyze_top_5(df)
    elif analysis_choice == "Visualizations":
        plot_genre_distribution(df)
    elif analysis_choice == "Song Distribution by Genre":
        plot_genre_distribution(df)
