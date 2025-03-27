# 🎵**Melodic Explorer** 🎵

# 📌 **Project** 
Melodic Explorer is a tool that can allow you to explore audio caracteristics of your favorites artists and tracks!

**Key Features**

- [x] **Feature 1** (1st sprint, 02/13/2025) - The user can browse a track by it's artist name ou track name and shows the audio caracteristics of the track.
- [x] **Feature 2** (2nd sprint, 02/27/2025) - The algorithm allows you to see the artist Top 5 or songs from 2018 to 2020 and also analyse every genre (Rock, Pop, EDM, Rap, Latin)
- [x] **Feature 3** (3rd sprint, 03/13/2025) - The algorithm allows you to explore the top tracks by genre and visualize the distribution of popular songs by genre. 
- [x] **Feature 4** (Last sprint, 03/27/2025) - The algorithm allows you to analyze the most represented lyrics by genre and/or artist and display several visualisations
# How to Launch the Interface 🚀

To launch the user interface and start exploring music trends, follow these steps:

**For Windows users, run any command below in CMD (not PowerShell)**

- [x] Clone the Repository:

git clone https://gitlab-mi.univ-reims.fr/mosb0002/management-projet-digitaux.git

- [x] Place yourself in the right path

cd management-projet-digitaux

- [x] Install Dependencies:

pip install -r requirements.txt

- [x] Run the Application:

streamlit ./app/main.py

- [x] Access the Interface: with the URL provided in the terminal

**Alternative way**

- [x] Download the project in zip format :

Go to Code => Download source code => zip

- [x] On Windows open CMD and run

cd "path of the app folder"

streamlit run main.py

# 📊 **Description of variables** 

* `track_id` :  song unique ID ;
* `track_name` :  song Name ;
* `track_artist` : song Artist ;
* `track popularity` : song Popularity (0-100) where higher is better ;
* `track_album_id` : album unique ID;
* `track_album_name` : song album name ;
* `track_album_release_date` : date when album released ;
* `playlist_name` : name of playlist ;
* `playlist_id` : playlist ID ;
* `playlist_genre` : playlist genre ;
* `playlist_subgenre` : playlist subgenre ;
* `danceability` : danceability describes how suitable a track is for dancing based on a combination of musical elements including tempo, rhythm stability, beat strength, and overall regularity. A value of 0.0 is least danceable and 1.0 is most danceable. ;
* `energy` : energy is a measure from 0.0 to 1.0 and represents a perceptual measure of intensity and activity. Typically, energetic tracks feel fast, loud, and noisy. For example, death metal has high energy, while a Bach prelude scores low on the scale. Perceptual features contributing to this attribute include dynamic range, perceived loudness, timbre, onset rate, and general entropy.
* `key` : the estimated overall key of the track. Integers map to pitches using standard Pitch Class notation . E.g. 0 = C, 1 = C♯/D♭, 2 = D, and so on. If no key was detected, the value is -1. ;
* `loudness` : the overall loudness of a track in decibels (dB). Loudness values are averaged across the entire track and are useful for comparing relative loudness of tracks. Loudness is the quality of a sound that is the primary psychological correlate of physical strength (amplitude). Values typical range between -60 and 0 db.;
* `lyrics` : lyrics of the song ;
* `mode` : mode indicates the modality (major or minor) of a track, the type of scale from which its melodic content is derived. Major is represented by 1 and minor is 0. ;
* `speechiness` : speechiness detects the presence of spoken words in a track. The more exclusively speech-like the recording (e.g. talk show, audio book, poetry), the closer to 1.0 the attribute value. Values above 0.66 describe tracks that are probably made entirely of spoken words. Values between 0.33 and 0.66 describe tracks that may contain both music and speech, either in sections or layered, including such cases as rap music. Values below 0.33 most likely represent music and other non-speech-like tracks. ;
* `acousticness` : a confidence measure from 0.0 to 1.0 of whether the track is acoustic. 1.0 represents high confidence the track is acoustic. ;
* `instrumentalness` : predicts whether a track contains no vocals. "Ooh" and "aah" sounds are treated as instrumental in this context. Rap or spoken word tracks are clearly "vocal". The closer the instrumentalness value is to 1.0, the greater likelihood the track contains no vocal content. Values above 0.5 are intended to represent instrumental tracks, but confidence is higher as the value approaches 1.0.0 ;
* `liveness` : detects the presence of an audience in the recording. Higher liveness values represent an increased probability that the track was performed live. A value above 0.8 provides strong likelihood that the track is live.;
* `valence` : a measure from 0.0 to 1.0 describing the musical positiveness conveyed by a track. Tracks with high valence sound more positive (e.g. happy, cheerful, euphoric), while tracks with low valence sound more negative (e.g. sad, depressed, angry). ;
* `tempo` : the overall estimated tempo of a track in beats per minute (BPM). In musical terminology, tempo is the speed or pace of a given piece and derives directly from the average beat duration. ;
* `duration_ms` : duration of song in milliseconds ;

# **Dataset**

The original dataset comes from TidyTuesday, a weekly data project on GitHub organised by the Data Science Learning Community : https://github.com/rfordatascience/tidytuesday/blob/main/data/2020/2020-01-21/spotify_songs.csv. 

The original dataset is under license Creative Commons Zero v1.0 Universal

This database was then supplemented by variables on lyrics and can be found here, this is the one we are using for this project : https://www.kaggle.com/datasets/imuhammad/audio-features-and-lyrics-of-spotify-songs

# **Repository structure**

**📂 `app/`** : Contains Python scripts for various project stages.  
- **`main.py`** : Core script enabling user interaction with the Melodic Explorer application 
- **📂 `interface/`** : Includes several functions to load, validate, and filter the dataset. This allows the user to search for a song or an artist.
- **📂 `tools/`** : A collection of scripts designed for performing statistical analysis and creating visualizations.     

**📂 `data/`** : Contains the datasets used for the project.
- **`spotify_songs.csv`** : raw dataset  

**📂 `docs/`** : Includes documentation related to the project
- **`rapport_mpd_grp1_melodic_explorer.pdf`** :  Melodic Explorer report in PDF format

**📂 `test/`** : Contains unit tests to ensure code reliability and robustness.  

**📄 `README.md`** : A document describing the project's organization and usage.  

**📄 `requirements.txt`** : Python packages needed to run the application. 



# **Authors 🤝**

This project was developed by 4 students from the “Statistique pour l'Evaluation et la Prévision” (SEP) master's program at the University of Reims Champagne-Ardenne (class of 2024-2025).

The contributors to this project are identified below :

- Antonin MOUILLET
- Jean-Marc OUATTARA 
- Séphora MOSBAH 
- Simon MALHEY 