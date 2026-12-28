from models.media import Media


class WebShow(Media):

    def __init__(self, title, genre, seasons=None):
        super().__init__(title, genre)
        self.seasons = seasons