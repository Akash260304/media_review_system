
import csv

from services.review_service import submit_review


def submit_bulk_reviews(file_name, user_id):

    successful = 0
    failed = 0

    with open(file_name, "r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            try:
                submit_review(
                    user_id=int(user_id),
                    media_id=int(row["media_id"]),
                    rating=int(row["rating"]),
                    comment=row["comment"]
                )

                successful += 1

            except (ValueError, KeyError) as error:
                print("Skipping row:", row, "| Error:", error)
                failed += 1

    print("\nBULK REVIEW SUMMARY")
    print("Successful:", successful)
    print("Failed:", failed)
