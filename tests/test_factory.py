import unittest
from patterns.media_factory import MediaFactory

class TestMediaFactory(unittest.TestCase):

    def test_create_movie(self):
        movie = MediaFactory.create_media("movie", title="Inception", genre="Sci-Fi", release_year=2010)
        self.assertEqual(movie.title, "Inception")
        self.assertEqual(movie.genre, "Sci-Fi")
        self.assertEqual(movie.release_year, 2010)

    def test_create_web_show(self):
        show = MediaFactory.create_media("web_show", title="Dark", genre="Thriller", seasons=3)
        self.assertEqual(show.title, "Dark")
        self.assertEqual(show.seasons, 3)

    def test_create_song(self):
        song = MediaFactory.create_media("song", title="Believer", genre="Rock", artist="Imagine Dragons")
        self.assertEqual(song.title, "Believer")
        self.assertEqual(song.artist, "Imagine Dragons")

    def test_invalid_media_type(self):
        with self.assertRaises(ValueError):
            MediaFactory.create_media("podcast", title="X", genre="Y")

    def test_repr(self):
        movie = MediaFactory.create_media("movie", title="Inception", genre="Sci-Fi")
        self.assertIn("Inception", repr(movie))

if __name__ == "__main__":
    unittest.main()