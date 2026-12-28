from models.media import Media

class Movie(Media):

    def __init__(self, title, genre, release_year=None, **kwargs):
        super().__init__(title, genre)
        self.release_year = release_year

    def __repr__(self):
        return (
            f"Movie(title={self.title!r}, genre={self.genre!r}, "
            f"release_year={self.release_year!r})"
        )