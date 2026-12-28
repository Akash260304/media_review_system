
import unittest
import uuid

from services.user_service import (
    create_user,
    verify_password,
    hash_password,
    get_user_by_username
)

from services.auth_service import (
    login,
    validate_session,
    logout
)


class TestAuthentication(unittest.TestCase):

    def setUp(self):

        self.username = f"test_{uuid.uuid4().hex[:8]}"
        self.password = "TestPassword123!"

        create_user(self.username, self.password)

    def test_user_registration(self):

        user = get_user_by_username(self.username)

        self.assertIsNotNone(user)
        self.assertEqual(user["username"], self.username)

    def test_password_hashing(self):

        hashed = hash_password(self.password)

        self.assertNotEqual(hashed, self.password)

        self.assertTrue(
            verify_password(self.password, hashed)
        )

    def test_wrong_password(self):

        hashed = hash_password(self.password)

        self.assertFalse(
            verify_password("WrongPassword", hashed)
        )

    def test_login(self):

        token = login(self.username, self.password)

        self.assertIsNotNone(token)

        user = validate_session(token)

        self.assertIsNotNone(user)
        self.assertEqual(user["username"], self.username)

        logout(token)

    def test_logout(self):

        token = login(self.username, self.password)

        result = logout(token)

        self.assertTrue(result)

        user = validate_session(token)

        self.assertIsNone(user)


if __name__ == "__main__":
    unittest.main()
