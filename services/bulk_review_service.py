import csv
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

from services.review_service import submit_review

logger = logging.getLogger(__name__)
def submit_bulk_reviews(file_name, user_id, max_workers=5):
    required_columns = {"media_id", "rating", "comment"}

    try:
        with open(file_name, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or has no header.")

            missing_columns = required_columns - set(reader.fieldnames)

            if missing_columns:
                raise ValueError(
                    f"Missing CSV columns: {', '.join(sorted(missing_columns))}"
                )

            rows = list(reader)

    except FileNotFoundError:
        raise FileNotFoundError(f"CSV file not found: {file_name}")

    if not rows:
        print("No reviews found in file.")
        return

    successful = 0
    failed = 0

    def process_row(row):
        media_id = row.get("media_id")
        rating = row.get("rating")
        comment = row.get("comment")

        if not media_id or not rating or not comment:
            raise ValueError("Missing media_id, rating, or comment.")

        submit_review(
            user_id=int(user_id),
            media_id=int(media_id),
            rating=int(rating),
            comment=comment.strip()
        )

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(process_row, row): row
            for row in rows
        }

        for future in as_completed(futures):
            row = futures[future]

            try:
                future.result()
                successful += 1

            except Exception as error:
                logger.warning(
                    "Skipping row: %s | Error: %s",
                    row,
                    error
                )
                failed += 1

    print("\nBULK REVIEW SUMMARY")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")