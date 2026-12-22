import httpx
from user_posts_client.client import get_user, get_posts, create_post

def main() -> None:

    user_id = 1
    headers = {
            "Accept": "application/json",
            "User-Agent": "user-posts-client/1.0"
        }
    with httpx.Client(base_url="https://jsonplaceholder.typicode.com", headers=headers) as client:
        user_data = get_user(client, user_id)
        user_posts = get_posts(client, user_id)
        print(f"User Data: {user_data}")
        print(f"User Posts: {user_posts}")

        # Create a new post
        new_post = create_post(client, user_id, "Hello", "my first post")
        print(f"Created Post: {new_post}")



if __name__ == "__main__":
    main()
