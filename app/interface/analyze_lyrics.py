import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords
import string

nltk.download('stopwords')
STOPWORDS = set(stopwords.words('english'))


def clean_lyrics(text):
    """
    Cleans lyrics:
    - Converts to lowercase
    - Removes punctuation
    - Removes stopwords
    parameter
    -----------
    str : text

    return
    --------------
    str : text(cleaned)
    """
    if pd.isna(text):
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = [word for word in text.split() if word not in STOPWORDS]
    return " ".join(words)


def display_lyrics_analysis(df):
    """
    Streamlit interface for analyzing song lyrics.
    parameters 
    ------------
    Dataframe
    return
    ------------
    plot : Most Frequently Used Words
     | 
    Float : avg(words count)
    """
    st.title("📖 Song Lyrics Analysis")
    
    # Check if lyrics column exists
    if "lyrics" not in df.columns:
        st.error("The dataset does not contain a 'lyrics' column.")
        return
    
    # Filter by genre or artist
    genre_list = df["playlist_genre"].dropna().unique().tolist()
    selected_genre = st.selectbox("Filter by music genre:", ["All"] + genre_list)
    if selected_genre != "All":
        df = df[df["playlist_genre"] == selected_genre]
    
    artist_list = df["track_artist"].dropna().unique().tolist()
    selected_artist = st.selectbox("Filter by artist:", ["All"] + artist_list)
    if selected_artist != "All":
        df = df[df["track_artist"] == selected_artist]
    
    # Analysis choice
    analysis_choice = st.radio("Choose an analysis:", ["Word Frequency", "Lyrics Length"])
    
    if analysis_choice == "Word Frequency":
        st.subheader("Most Frequently Used Words")
        all_lyrics = " ".join(df["lyrics"].dropna().apply(clean_lyrics))
        word_series = pd.Series(all_lyrics.split()).value_counts().head(20)
        st.bar_chart(word_series)
    
    elif analysis_choice == "Lyrics Length":
        st.subheader("📏 Average Lyrics Length")
        df["word_count"] = df["lyrics"].dropna().apply(lambda x: len(clean_lyrics(x).split()))
        
        avg_words_per_song = df["word_count"].mean()
        st.write(f"Average lyrics length per song: **{avg_words_per_song:.2f} words**")


def display_analyze_lyrics(df):
    """
    Directly displays the lyrics analysis (without adding a second menu).
    """
    display_lyrics_analysis(df)