
from services.media_service import (
    add_media,
    list_media,
    search_media
)

add_media("Inception", "movie", "Sci-Fi")
add_media("Dark", "web_show", "Thriller")
add_media("Perfect", "song", "Pop")

print("\nALL MEDIA")

for media in list_media():
    print(dict(media))

print("\nSEARCH RESULTS")

for media in search_media("Inception"):
    print(dict(media))
