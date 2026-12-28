from models.media import Media

class Song(Media):

    def __init__(self, title, genre, artist=None, **kwargs):
        super().__init__(title, genre)
        self.artist = artist

    def __repr__(self):
        return (
            f"Song(title={self.title!r}, genre={self.genre!r}, "
            f"artist={self.artist!r})"
        )