#library
import pandas as pd
import streamlit as st # pour produire une page html offrant des resultats plus lisible

#chargement de la base
df_song = pd.read_csv("data/spotify_songs.csv")
print(df_song.head())
#suppression des potentiels doublons
df_song = df_song.drop_duplicates()

# Titre de l'interface
st.title("🎵 Explorateur des chansons présentent sur Spotify ")
# presentaion
st.write("Bienvenue sur l'outil d'exploration des chansons répertoriées sur Spotify. Vous pouvez rechercher un morceau ou un artiste pour obtenir des détails sur ses caractéristiques musicales.")

# barre de recherche
search_query = st.text_input("🔍 Entrez le nom d'un morceau ou d'un artiste :")

# Filtrer les résultats
if search_query:
    results = df_song[(df_song['track_name'].str.contains(search_query, case=False, na=False)) |
                      (df_song['track_artist'].str.contains(search_query, case=False, na=False))]

    if not results.empty:
        st.write(f"### 🎧 Résultats pour '{search_query}'")
        st.dataframe(results[['track_name', 'track_artist', 'track_popularity', 'playlist_genre', 'danceability', 'energy', 'tempo']])
    else:
        st.write("❌ Aucun résultat trouvé. Veuillez saisir le nom d'un titre ou d'un artiste.")
        
    # afficher des infos sur les variables
    st.write("### ℹ️ Descriptif des variables musicales")
    st.write("- 🎤 **track_artist** : Nom de l'artiste interprétant la chanson.")
    st.write("- 🎼 **playlist_genre** : Genre principal de la playlist à laquelle la chanson appartient.")
    st.write("- 📈 **track_popularity** : Score de popularité de la chanson sur une échelle de 0 à 100, basé sur le nombre total de lectures et la récence de ces écoutes.")
    st.write("- 💃 **danceability** : Score entre 0 et 1 indiquant à quel point une chanson est adaptée à la danse, basé sur le tempo, la stabilité du rythme et la régularité du beat.")
    st.write("- ⚡ **energy** : Niveau d'intensité perçue d'une chanson, basé sur des critères comme le volume sonore, la dynamique et la densité instrumentale.")
    st.write("- 🎵 **tempo** : Vitesse de la chanson en battements par minute (BPM), représentant son rythme global.")
 
# Ajout d'une section informative
st.write("\n**ℹ️ À propos de cet outil**")
st.write("Cet explorateur contient 18.454 titres différents de tous genres musicaux.")


# Personnalisation des couleurs interface 
# petite ambiance à la sauce spotify
st.markdown("""
    <style>
        body {
            background-color: #121212;
            color: #FFFFFF;
        }
        .stTextInput>div>div>input {
            background-color: #1DB954;
            color: #000000;
        }
        .stDataFrame {
            background-color: #282828;
            color: #FFFFFF;
        }
        h1, h2, h3 {
            color: #1DB954;
        }
    </style>
""", unsafe_allow_html=True)

