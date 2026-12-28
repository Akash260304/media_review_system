
import argparse
import getpass
import os
from pathlib import Path

from services.favorite_service import add_favorite, remove_favorite

from services.media_service import (
    add_media,
    list_media,
    search_media,
    get_top_rated
)

from services.bulk_review_service import submit_bulk_reviews
from services.review_service import submit_review
from services.recommendation_service import recommend_media
from services.notification_service import NotificationService

from services.auth_service import (
    login,
    validate_session,
    logout
)

from services.user_service import create_user


# ==========================================
# SESSION MANAGEMENT
# ==========================================

SESSION_FILE = Path(
    os.environ.get(
        "MEDIA_SESSION_FILE",
        Path(__file__).resolve().parent / ".session"
    )
)


def save_session(token):
    SESSION_FILE.write_text(token, encoding="utf-8")


def get_session():

    if not SESSION_FILE.exists():
        return None

    return SESSION_FILE.read_text(encoding="utf-8").strip()


def clear_session():

    if SESSION_FILE.exists():
        SESSION_FILE.unlink()


def get_logged_in_user():

    token = get_session()

    if not token:
        raise PermissionError("Please login first.")

    user = validate_session(token)

    if not user:
        clear_session()
        raise PermissionError("Session expired. Please login again.")

    return user


# ==========================================
# AUTHENTICATION
# ==========================================

def register_user():

    username = input("Enter username: ").strip()
    password = getpass.getpass("Enter password: ")

    try:
        create_user(username, password)
        print("Registration successful!")

    except ValueError as error:
        print("Registration failed:", error)


def login_user():

    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")

    try:
        token = login(username, password)
        save_session(token)
        print("Login successful!")

    except ValueError as error:
        print("Login failed:", error)


def logout_user():

    token = get_session()

    if not token:
        print("You are not logged in.")
        return

    logout(token)
    clear_session()

    print("Logged out successfully!")


# ==========================================
# MEDIA MANAGEMENT
# ==========================================

def show_media():

    media_list = list_media()

    print("\nAVAILABLE MEDIA")
    print("-" * 60)

    for media in media_list:

        print(
            f'{media["media_id"]}. '
            f'{media["title"]} | '
            f'{media["media_type"]} | '
            f'{media["genre"]}'
        )

    if not media_list:
        print("No media available.")


def search(title):

    results = search_media(title)

    print("\nSEARCH RESULTS")
    print("-" * 60)

    for media in results:
        print(dict(media))

    if not results:
        print("No media found.")


def top_rated():

    results = get_top_rated()

    print("\nTOP RATED MEDIA")
    print("-" * 60)

    for media in results:

        print(
            f'{media["title"]} | '
            f'{media["media_type"]} | '
            f'Rating: {media["average_rating"]} | '
            f'Reviews: {media["total_reviews"]}'
        )

    if not results:
        print("No rated media available.")


def add_new_media(title, media_type, genre):

    media_id = add_media(
        title,
        media_type.lower(),
        genre
    )

    print(f"\nMedia added successfully!")
    print(f"Media ID: {media_id}")


# ==========================================
# REVIEW MANAGEMENT
# ==========================================

def review(media_id, rating, comment, user_id):

    submit_review(
        user_id,
        media_id,
        rating,
        comment
    )

    print("Review submitted successfully!")


def bulk_review(file_name, user_id):

    submit_bulk_reviews(
        file_name,
        user_id
    )


# ==========================================
# RECOMMENDATION ENGINE
# ==========================================

def recommend(user_id):

    results = recommend_media(user_id)

    print("\nRECOMMENDATIONS")
    print("-" * 60)

    for media in results:

        print(
            f'{media["title"]} | '
            f'{media["genre"]} | '
            f'Rating: {media["average_rating"]}'
        )

    if not results:
        print("No recommendations available.")


# ==========================================
# NOTIFICATION MANAGEMENT
# ==========================================

def notifications(user_id):

    service = NotificationService()

    results = service.get_notifications(user_id)

    print("\nNOTIFICATIONS")
    print("-" * 60)

    for notification in results:
        print(notification)

    if not results:
        print("No notifications found.")


# ==========================================
# FAVORITE MANAGEMENT
# ==========================================

def favorite_media(user_id, media_id):

    add_favorite(user_id, media_id)

    print("Media added to favourites!")


def unfavorite_media(user_id, media_id):

    removed = remove_favorite(user_id, media_id)

    if removed:
        print("Media removed from favourites!")
    else:
        print("Media was not in your favourites.")


# ==========================================
# MAIN CLI
# ==========================================

def main():

    parser = argparse.ArgumentParser(
        description="Media Review System"
    )

    # AUTHENTICATION COMMANDS

    parser.add_argument(
        "--register",
        action="store_true"
    )

    parser.add_argument(
        "--login",
        action="store_true"
    )

    parser.add_argument(
        "--logout",
        action="store_true"
    )

    # PUBLIC COMMANDS

    parser.add_argument(
        "--list",
        action="store_true"
    )

    parser.add_argument(
        "--search",
        type=str
    )

    parser.add_argument(
        "--top-rated",
        action="store_true"
    )

    # PROTECTED COMMANDS

    parser.add_argument(
        "--review",
        nargs=3,
        metavar=("MEDIA_ID", "RATING", "COMMENT")
    )

    parser.add_argument(
        "--bulk-review",
        type=str
    )

    parser.add_argument(
        "--recommend",
        action="store_true"
    )

    parser.add_argument(
        "--notification",
        action="store_true"
    )

    parser.add_argument(
        "--add-media",
        nargs=3,
        metavar=("TITLE", "TYPE", "GENRE")
    )

    parser.add_argument(
        "--favorite",
        type=int,
        metavar="MEDIA_ID"
    )

    parser.add_argument(
        "--unfavorite",
        type=int,
        metavar="MEDIA_ID"
    )

    args = parser.parse_args()

    try:

        # AUTHENTICATION

        if args.register:

            register_user()
            return

        elif args.login:

            login_user()
            return

        elif args.logout:

            logout_user()
            return

        # PUBLIC COMMANDS

        elif args.list:

            show_media()
            return

        elif args.search:

            search(args.search)
            return

        elif args.top_rated:

            top_rated()
            return

        # PROTECTED COMMANDS

        elif (
            args.review
            or args.bulk_review
            or args.recommend
            or args.notification
            or args.add_media
            or args.favorite is not None
            or args.unfavorite is not None
        ):

            user = get_logged_in_user()
            user_id = user["user_id"]

            # SUBMIT SINGLE REVIEW

            if args.review:

                media_id, rating, comment = args.review

                review(
                    int(media_id),
                    int(rating),
                    comment,
                    user_id
                )

            # BULK REVIEW

            elif args.bulk_review:

                bulk_review(
                    args.bulk_review,
                    user_id
                )

            # RECOMMENDATIONS

            elif args.recommend:

                recommend(user_id)

            # NOTIFICATIONS

            elif args.notification:

                notifications(user_id)

            # ADD MEDIA

            elif args.add_media:

                title, media_type, genre = args.add_media

                add_new_media(
                    title,
                    media_type,
                    genre
                )

            # ADD FAVORITE

            elif args.favorite is not None:

                favorite_media(
                    user_id,
                    args.favorite
                )

            # REMOVE FAVORITE

            elif args.unfavorite is not None:

                unfavorite_media(
                    user_id,
                    args.unfavorite
                )

        else:

            parser.print_help()

    except (
        PermissionError,
        ValueError,
        RuntimeError,
        OSError
    ) as error:

        print("\nError:", error)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()
