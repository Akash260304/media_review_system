
import os
import sys
import uuid
import tempfile
import unittest
import subprocess

from pathlib import Path

from services.user_service import create_user, get_user_by_username
from services.media_service import add_media
from services.auth_service import login
from services.review_service import get_reviews


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLI_FILE = PROJECT_ROOT / "media_review.py"


class TestMultiProcessReviews(unittest.TestCase):

    def setUp(self):

        # Create unique test user
        unique = uuid.uuid4().hex[:8]

        username = f"process_user_{unique}"
        password = "Password123!"

        create_user(username, password)

        user = get_user_by_username(username)
        self.user_id = user["user_id"]

        # Create test media
        self.media_id = add_media(
            f"Process Test Movie {unique}",
            "movie",
            "Action"
        )

        # Login and generate session token
        self.token = login(username, password)

        # Create temporary session file
        self.temp_dir = tempfile.TemporaryDirectory()

        self.session_file = Path(
            self.temp_dir.name
        ) / ".session"

        self.session_file.write_text(
            self.token,
            encoding="utf-8"
        )

    def tearDown(self):

        self.temp_dir.cleanup()

    def test_multiple_cli_processes(self):

        processes = []

        # Launch five independent CLI processes
        for i in range(5):

            environment = os.environ.copy()

            environment["MEDIA_SESSION_FILE"] = str(
                self.session_file
            )

            process = subprocess.Popen(
                [
                    sys.executable,
                    str(CLI_FILE),
                    "--review",
                    str(self.media_id),
                    "5",
                    f"Review from process {i}"
                ],
                cwd=PROJECT_ROOT,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )

            processes.append(process)

        # Wait for all processes to finish
        for process in processes:

            stdout, stderr = process.communicate(
                timeout=30
            )

            self.assertEqual(
                process.returncode,
                0,
                msg=f"Process failed:\n{stdout}\n{stderr}"
            )

        # Verify all five reviews were inserted
        reviews = get_reviews(self.media_id)

        self.assertEqual(len(reviews), 5)


if __name__ == "__main__":
    unittest.main()
