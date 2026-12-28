import argparse
import getpass
import os
import logging
from pathlib import Path

from database.db_manager import initialize_database, cleanup_expired_sessions

from services.favorite_service import add_favorite, remove_favorite

from services.media_service import (
    add_media,
    list_media,
    search_media,
    get_top_rated
)

from services.bulk_review_service import submit_bulk_reviews
from services.review_service import submit_review, get_reviews, get_average_rating
from services.recommendation_service import recommend_media
from services.notification_service import NotificationService

from services.auth_service import (
    login,
    validate_session,
    logout
)

from services.user_service import create_user

# ==========================================
# LOGGING CONFIGURATION
# ==========================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

logger = logging.getLogger(__name__)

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
    media_id = add_media(title, media_type.lower(), genre)
    print(f"\nMedia added successfully!")
    print(f"Media ID: {media_id}")

# ==========================================
# REVIEW MANAGEMENT
# ==========================================

def review(media_id, rating, comment, user_id):
    submit_review(user_id, media_id, rating, comment)
    print("Review submitted successfully!")

def bulk_review(file_name, user_id):
    submit_bulk_reviews(file_name, user_id)

def show_reviews(media_id):
    """Show reviews for a specific media item."""
    reviews = get_reviews(media_id)
    avg = get_average_rating(media_id)

    print(f"\nREVIEWS FOR MEDIA ID {media_id}")
    print(f"Average Rating: {avg.get('average_rating', 'N/A')} "
          f"({avg.get('total_reviews', 0)} reviews)")
    print("-" * 60)
    for r in reviews:
        print(
            f"  {r['username']} | "
            f"Rating: {r['rating']} | "
            f"{r['comment']} | "
            f"{r['created_at']}"
        )
    if not reviews:
        print("No reviews found.")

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
            f'Rating: {media["average_rating"] or "N/A"}'
        )
    if not results:
        print("No recommendations available.")

# ==========================================
# NOTIFICATION MANAGEMENT
# ==========================================

def notifications(user_id, media_id=None):
    service = NotificationService()
    if media_id:
        results = service.get_notifications_for_media(user_id, media_id)
    else:
        results = service.get_notifications(user_id)

    print("\nNOTIFICATIONS")
    print("-" * 60)
    for notification in results:
        status = "🔵" if not notification["is_read"] else "⚪"
        print(
            f'  {status} [{notification["created_at"]}] '
            f'{notification.get("title", "")} - '
            f'{notification["message"]}'
        )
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
    # Auto-initialize database and cleanup expired sessions
    from database.db_manager import initialize_database, cleanup_expired_sessions
    initialize_database()
    cleanup_expired_sessions()

    # Auto-initialize database
    initialize_database()

    # Clean up expired sessions
    cleanup_expired_sessions()

    parser = argparse.ArgumentParser(
        description="Media Review System — CLI"
    )

    # AUTHENTICATION COMMANDS
    parser.add_argument("--register", action="store_true",
                        help="Register a new user")
    parser.add_argument("--login", action="store_true",
                        help="Login to your account")
    parser.add_argument("--logout", action="store_true",
                        help="Logout from your account")

    # PUBLIC COMMANDS
    parser.add_argument("--list", action="store_true",
                        help="View all media")
    parser.add_argument("--search", type=str, metavar="TITLE",
                        help="Search media by title")
    parser.add_argument("--top-rated", action="store_true",
                        help="View top-rated media")

    # PROTECTED COMMANDS
    parser.add_argument("--review", nargs=3,
                        metavar=("MEDIA_ID", "RATING", "COMMENT"),
                        help="Submit a review")
    parser.add_argument("--bulk-review", type=str, metavar="FILE",
                        help="Submit reviews from CSV file")

    # Spec: --recommend <user_id>  (optional arg, defaults to logged-in user)
    parser.add_argument("--recommend", nargs="?", const="self",
                        type=str, metavar="USER_ID",
                        help="Get recommendations (optionally for a specific user)")

    # Spec: --notification <media_id>
    parser.add_argument("--notification", nargs="?", const="all",
                        type=str, metavar="MEDIA_ID",
                        help="Get notifications (optionally filtered by media ID)")

    parser.add_argument("--reviews", type=int, metavar="MEDIA_ID",
                        help="View reviews for a specific media")

    parser.add_argument("--add-media", nargs=3,
                        metavar=("TITLE", "TYPE", "GENRE"),
                        help="Add a new media item")
    parser.add_argument("--favorite", type=int, metavar="MEDIA_ID",
                        help="Add media to favourites")
    parser.add_argument("--unfavorite", type=int, metavar="MEDIA_ID",
                        help="Remove media from favourites")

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
        elif args.reviews is not None:
            show_reviews(args.reviews)
            return

        # PROTECTED COMMANDS
        elif (
            args.review
            or args.bulk_review
            or args.recommend is not None
            or args.notification is not None
            or args.add_media
            or args.favorite is not None
            or args.unfavorite is not None
        ):
            user = get_logged_in_user()
            user_id = user["user_id"]

            if args.review:
                media_id, rating, comment = args.review
                review(int(media_id), int(rating), comment, user_id)

            elif args.bulk_review:
                bulk_review(args.bulk_review, user_id)

            elif args.recommend is not None:
                if args.recommend == "self":
                    recommend(user_id)
                else:
                    recommend(int(args.recommend))

            elif args.notification is not None:
                if args.notification == "all":
                    notifications(user_id)
                else:
                    notifications(user_id, int(args.notification))

            elif args.add_media:
                title, media_type, genre = args.add_media
                add_new_media(title, media_type, genre)

            elif args.favorite is not None:
                favorite_media(user_id, args.favorite)

            elif args.unfavorite is not None:
                unfavorite_media(user_id, args.unfavorite)

        else:
            parser.print_help()

    except (PermissionError, ValueError, RuntimeError, OSError) as error:
        print("\nError:", error)

if __name__ == "__main__":
    main()