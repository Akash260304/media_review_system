from models.media import Media


class Movie(Media):

    def __init__(self, title, genre, release_year=None):
        super().__init__(title, genre)
        self.release_year = release_year