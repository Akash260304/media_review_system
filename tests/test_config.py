import os
import tempfile
from pathlib import Path

TEST_DB = Path(tempfile.gettempdir()) / "media_review_test.db"

os.environ["MEDIA_DB_PATH"] = str(TEST_DB)

from database.db_manager import initialize_database

initialize_database()