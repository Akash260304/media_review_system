
import unittest
import sqlite3
import tempfile
import os


class TestDatabase(unittest.TestCase):

    def setUp(self):

        self.temp_file = tempfile.NamedTemporaryFile(
            suffix=".db",
            delete=False
        )

        self.db_path = self.temp_file.name
        self.temp_file.close()

        self.conn = sqlite3.connect(self.db_path)
        self.conn.execute("PRAGMA foreign_keys = ON")

        self.conn.executescript("""
            CREATE TABLE users (
                user_id INTEGER PRIMARY KEY,
                username TEXT UNIQUE NOT NULL
            );

            CREATE TABLE media (
                media_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL
            );

            CREATE TABLE reviews (
                review_id INTEGER PRIMARY KEY,
                user_id INTEGER,
                media_id INTEGER,
                rating INTEGER CHECK(rating BETWEEN 1 AND 5),
                FOREIGN KEY(user_id) REFERENCES users(user_id),
                FOREIGN KEY(media_id) REFERENCES media(media_id)
            );
        """)

        self.conn.commit()

    def tearDown(self):

        self.conn.close()
        os.remove(self.db_path)

    def test_user_insert(self):

        self.conn.execute("""
            INSERT INTO users (username)
            VALUES ('akash')
        """)

        self.conn.commit()

        result = self.conn.execute(
            "SELECT username FROM users"
        ).fetchone()

        self.assertEqual(result[0], "akash")

    def test_media_insert(self):

        self.conn.execute("""
            INSERT INTO media (title)
            VALUES ('Inception')
        """)

        self.conn.commit()

        result = self.conn.execute(
            "SELECT title FROM media"
        ).fetchone()

        self.assertEqual(result[0], "Inception")

    def test_invalid_rating(self):

        self.conn.execute("""
            INSERT INTO users (username)
            VALUES ('testuser')
        """)

        self.conn.execute("""
            INSERT INTO media (title)
            VALUES ('Test Movie')
        """)

        with self.assertRaises(sqlite3.IntegrityError):

            self.conn.execute("""
                INSERT INTO reviews
                (user_id, media_id, rating)
                VALUES (1, 1, 7)
            """)


if __name__ == "__main__":
    unittest.main()
