# 🎵**EXPLORATEUR DES MUSIQUES SUR SPOTIFY** 🎵

**Cours :** SEP0803 - Management de projets digitaux

# 📌 **Projet** 
Création d'un algorithme permettant d'explorer les caractéristique de vos chansons et vos artistes préférées (tempo, tonalité, genre, nom de l'album etc...)

**Fonctionnalités**

- [x] Fonctionnalité 1 (1er sprint, 13/02/2025) - L'utilisateur peut chercher un morceau par nom de l'artiste ou de la chanson et affiche les principales caractéristiques du morceau.

# 📊 **Description des variables** 

* `track_id` :  ID unique de la chanson ;
* `track_name` :  nom de la chanson ;
* `track_artist` : artiste de la chanson ;
* `lyrics` :  paroles de la chanson ;
* `track popularity` : popularité de la chanson (0-100) où 100 c'est très populaire ;
* `track_album_id` : ID unique de l'album ;
* `track_album_name` : nom de l'album de la chanson ;
* `track_album_release_date` : date de sortie de l'album ;
* `playlist_name` : nom de la playlist ;
* `playlist_id` : ID de la playlist ;
* `playlist_genre` : genre de la playlist ;
* `playlist_subgenre` : sous-genre de la playlist ;
* `danceability` : décrit dans quelle mesure un morceau se prête à la danse sur la base d'une combinaison d'éléments musicaux tels que le tempo, la stabilité du rythme, la force de la pulsation et la régularité générale. Une valeur de 0,0 est la moins dansante et une valeur de 1,0 est la plus dansante ;
* `energy` : est une mesure comprise entre 0,0 et 1,0 et représente une mesure perceptuelle de l'intensité et de l'activité. En règle générale, les morceaux énergiques sont rapides, forts et bruyants. Par exemple, le death metal a une énergie élevée, tandis qu'un prélude de Bach obtient un score faible sur l'échelle. Les caractéristiques perceptives contribuant à cet attribut comprennent la gamme dynamique, l'intensité sonore perçue, le timbre, la vitesse d'apparition et l'entropie générale.
* `key` : la tonalité globale estimée de la piste. Les nombres entiers correspondent aux hauteurs en utilisant la notation standard de la classe de hauteur . Par exemple, 0 = C, 1 = C♯/D♭, 2 = D, et ainsi de suite. Si aucune clé n'a été détectée, la valeur est -1. ;
* `loudness` : l'intensité sonore globale d'une piste en décibels (dB). Les valeurs d'intensité sonore sont calculées en moyenne sur l'ensemble de la piste et sont utiles pour comparer l'intensité sonore relative des pistes. L'intensité sonore est la qualité d'un son qui est le principal corrélat psychologique de la force physique (amplitude). Les valeurs se situent généralement entre -60 et 0 db ;
* `mode` : indique la modalité (majeure ou mineure) d'une piste, le type d'échelle à partir duquel son contenu mélodique est dérivé. Le mode majeur est représenté par 1 et le mode mineur par 0 ;
* `speechiness` : détecte la présence de mots parlés dans une piste. Plus l'enregistrement est exclusivement vocal (par exemple, talk-show, livre audio, poésie), plus la valeur de l'attribut est proche de 1,0. Les valeurs supérieures à 0,66 décrivent des pistes qui sont probablement composées exclusivement de paroles. Les valeurs comprises entre 0,33 et 0,66 décrivent des pistes qui peuvent contenir à la fois de la musique et de la parole, soit en sections, soit en couches, y compris des cas tels que la musique rap. Les valeurs inférieures à 0,33 représentent très probablement de la musique et d'autres pistes ne ressemblant pas à de la parole ;
* `acousticness` : mesure de 0,0 à 1,0 pour déterminer si la piste est acoustique. 1,0 représente une confiance élevée dans le fait que la piste est acoustique ;
* `instrumentalness` : détermine si une piste ne contient pas de voix. Les sons « Ooh » et « aah » sont considérés comme instrumentaux dans ce contexte. Les morceaux de rap ou de musique parlée sont clairement « vocaux ». Plus la valeur de l'instrumentalité est proche de 1,0, plus il est probable que la piste ne contienne pas de contenu vocal. Les valeurs supérieures à 0,5 sont censées représenter des pistes instrumentales, mais la confiance est d'autant plus grande que la valeur se rapproche de 1,0 ;
* `liveness` : détecte la présence d'un public dans l'enregistrement. Des valeurs de vivacité plus élevées représentent une probabilité accrue que la piste ait été jouée en direct. Une valeur supérieure à 0,8 indique une forte probabilité que la piste soit jouée en direct ;
* `valence` : une mesure de 0,0 à 1,0 décrivant la positivité musicale transmise par une piste. Les morceaux ayant une valence élevée sonnent plus positivement (par exemple, heureux, gai, euphorique), tandis que les morceaux ayant une valence faible sonnent plus négativement (par exemple, triste, déprimé, en colère) ;
* `tempo` : le tempo global estimé d'une piste en battements par minute (BPM). Dans la terminologie musicale, le tempo est la vitesse ou le rythme d'un morceau donné et découle directement de la durée moyenne des battements ;
* `duration_ms` : durée de la chanson en millisecondes ;
* `language` : langue des paroles ;

# **Source**

https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-01-21

# **Structure du dépôt**

📂 data/ : contient le fichier de la base de donnée au format .csv  
📂 script/ : contient le script python de l'algorithme

# **Équipe**

- Antonin MOUILLET (SEP APE)
- Jean-Marc OUATTARA (SEP APE)
- Séphora MOSBAH (SEP APE)
- Simon MALHEY (SEP MA)