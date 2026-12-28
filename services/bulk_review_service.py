import csv
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

from services.review_service import submit_review

logger = logging.getLogger(__name__)

def submit_bulk_reviews(file_name, user_id, max_workers=5):
    rows = []
    with open(file_name, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    if not rows:
        print("No reviews found in file.")
        return

    successful = 0
    failed = 0

    def process_row(row):
        submit_review(
            user_id=int(user_id),
            media_id=int(row["media_id"]),
            rating=int(row["rating"]),
            comment=row["comment"]
        )

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(process_row, row): row for row in rows}
        for future in as_completed(futures):
            row = futures[future]
            try:
                future.result()
                successful += 1
            except (ValueError, KeyError) as error:
                logger.warning("Skipping row: %s | Error: %s", row, error)
                failed += 1
            except Exception as error:
                logger.error("Unexpected error: %s | %s", row, error)
                failed += 1

    print(f"\nBULK REVIEW SUMMARY")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")