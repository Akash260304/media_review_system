from models.media import Media

class WebShow(Media):

    def __init__(self, title, genre, seasons=None, **kwargs):
        super().__init__(title, genre)
        self.seasons = seasons

    def __repr__(self):
        return (
            f"WebShow(title={self.title!r}, genre={self.genre!r}, "
            f"seasons={self.seasons!r})"
        )