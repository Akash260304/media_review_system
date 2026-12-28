from models.movie import Movie
from models.web_show import WebShow
from models.song import Song


class MediaFactory:

    @staticmethod
    def create_media(media_type, **kwargs):

        media_types = {
            "movie": Movie,
            "web_show": WebShow,
            "song": Song
        }

        media_class = media_types.get(media_type.lower())

        if not media_class:
            raise ValueError("Invalid media type")

        return media_class(**kwargs)