import streamlit as st
import pandas as pd
from modules.fonctions import load_data, filter_songs
from modules.ui import display_home, display_top_explorer, display_audio_analysis

# Load data
df_songs = load_data("../data/spotify_songs.csv")

# Sidebar
st.sidebar.header("Menu")
sidebar_choice = st.sidebar.selectbox(
    "What would you like to do?",
    ["Home", "▪️ Explore a Top", "▪️ Analyze Audio Features"]
)

# Display the interface based on selection
def main():
    dispatcher = {
        "Home": display_home,
        "▪️ Explore a Top": display_top_explorer,
        "▪️ Analyze Audio Features": display_audio_analysis
    }

    if sidebar_choice in dispatcher:
        dispatcher[sidebar_choice](df_songs)

if __name__ == "__main__":
    main()
