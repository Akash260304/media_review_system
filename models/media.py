class Media:

    def __init__(self, title, genre, media_id=None):

        self.title = title
        self.genre = genre
        self.media_id = media_id

    def display_details(self):

        print("Title:", self.title)
        print("Genre:", self.genre)
        print("Media ID:", self.media_id)