from user_posts_client.client import get_user, get_posts


def main() -> None:
    user_id = 1
    user_data = get_user(user_id)
    user_posts = get_posts(user_id)
    print(f"User Data: {user_data}")
    print(f"User Posts: {user_posts}")

if __name__ == "__main__":
    main()
