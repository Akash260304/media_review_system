from models.media import Media


class Song(Media):

    def __init__(self, title, genre, artist=None):
        super().__init__(title, genre)
        self.artist = artist