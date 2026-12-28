class Media:

    def __init__(self, title, genre, media_id=None):
        if not title or not title.strip():
            raise ValueError("Title cannot be empty.")

        self.title = title.strip()
        self.genre = genre
        self.media_id = media_id

    def display_details(self):
        return (
            f"Title: {self.title} | "
            f"Genre: {self.genre} | "
            f"Media ID: {self.media_id}"
        )

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"title={self.title!r}, "
            f"genre={self.genre!r}, "
            f"media_id={self.media_id!r})"
        )

    def __str__(self):
        return self.display_details()