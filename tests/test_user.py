from services.user_service import (
    create_user,
    get_user_by_username,
    verify_password
)


def main():

    create_user("test123", "test123")

    user = get_user_by_username("akash")

    print("User:", dict(user) if user else None)


if __name__ == "__main__":
    main()






