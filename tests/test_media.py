
import unittest

from services.media_service import (
    add_media,
    list_media,
    search_media
)


# ==========================================
# MEDIA DEMONSTRATION
# ==========================================

def main():

    add_media("Inception", "movie", "Sci-Fi")
    add_media("Dark", "web_show", "Thriller")
    add_media("Perfect", "song", "Pop")

    print("\nALL MEDIA")

    for media in list_media():
        print(dict(media))

    print("\nSEARCH RESULTS")

    for media in search_media("Inception"):
        print(dict(media))


# ==========================================
# MEDIA UNIT TESTS
# ==========================================

class TestMedia(unittest.TestCase):

    def test_add_media(self):

        media_id = add_media(
            "Test Inception",
            "movie",
            "Sci-Fi"
        )

        self.assertIsInstance(media_id, int)
        self.assertGreater(media_id, 0)

    def test_list_media(self):

        add_media(
            "Test Dark",
            "web_show",
            "Thriller"
        )

        results = list_media()

        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0)

    def test_search_media(self):

        add_media(
            "Unique Search Movie",
            "movie",
            "Action"
        )

        results = search_media("Unique Search Movie")

        self.assertGreater(len(results), 0)
        self.assertEqual(
            results[0]["title"],
            "Unique Search Movie"
        )


if __name__ == "__main__":
    main()
