from patterns.media_factory import MediaFactory

movie = MediaFactory.create_media(
    "movie",
    title="Inception",
    genre="Sci-Fi",
    release_year=2010
)

show = MediaFactory.create_media(
    "web_show",
    title="Dark",
    genre="Thriller",
    seasons=3
)

song = MediaFactory.create_media(
    "song",
    title="Believer",
    genre="Rock",
    artist="Imagine Dragons"
)

print(movie.__dict__)
print(show.__dict__)
print(song.__dict__)