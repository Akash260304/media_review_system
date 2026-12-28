
import unittest
import uuid

from services.user_service import (
    create_user,
    get_user_by_username,
    verify_password
)


# ==========================================
# USER DEMONSTRATION
# ==========================================

def main():

    username = f"demo_{uuid.uuid4().hex[:8]}"

    create_user(username, "test123")

    user = get_user_by_username(username)

    print("User:", dict(user) if user else None)


# ==========================================
# USER UNIT TESTS
# ==========================================

class TestUser(unittest.TestCase):

    def setUp(self):

        unique = uuid.uuid4().hex[:8]

        self.username = f"test_user_{unique}"
        self.password = "Password123!"

    def test_create_user(self):

        result = create_user(
            self.username,
            self.password
        )

        self.assertTrue(result)

    def test_get_user_by_username(self):

        create_user(
            self.username,
            self.password
        )

        user = get_user_by_username(self.username)

        self.assertIsNotNone(user)
        self.assertEqual(user["username"], self.username)

    def test_password_verification(self):

        create_user(
            self.username,
            self.password
        )

        user = get_user_by_username(self.username)

        # Retrieve the stored password hash directly
        from database.db_manager import connection

        with connection() as conn:
            result = conn.execute(
                "SELECT password_hash FROM users WHERE username = ?",
                (self.username,)
            ).fetchone()

        self.assertTrue(
            verify_password(
                self.password,
                result["password_hash"]
            )
        )

    def test_wrong_password(self):

        create_user(
            self.username,
            self.password
        )

        from database.db_manager import connection

        with connection() as conn:
            result = conn.execute(
                "SELECT password_hash FROM users WHERE username = ?",
                (self.username,)
            ).fetchone()

        self.assertFalse(
            verify_password(
                "WrongPassword123!",
                result["password_hash"]
            )
        )

    def test_duplicate_username(self):

        create_user(
            self.username,
            self.password
        )

        with self.assertRaises(ValueError):
            create_user(
                self.username,
                "AnotherPassword123!"
            )

    def test_empty_username(self):

        with self.assertRaises(ValueError):
            create_user("", self.password)


if __name__ == "__main__":
    main()
