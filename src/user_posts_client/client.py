import httpx
from user_posts_client.models import Post, User



def get_user(client: httpx.Client, user_id: int) -> User:
    """
    Fetches user data from the API.

    Args:
        user_id (int): The ID of the user to fetch.

    Returns:
        User: The user data.
    """
    r = client.get(f"/users/{user_id}")
    r.raise_for_status()
    return User.model_validate(r.json())
    # Placeholder implementation - replace with actual API call


def get_posts(client: httpx.Client, user_id: int) -> list[Post]:
    """
    Fetches posts for a specific user from the API.

    Args:
        user_id (int): The ID of the user whose posts to fetch.

    Returns:
        list[Post]: The list of posts.
    """

    r = client.get("/posts", params={"userId": user_id})
    r.raise_for_status()
    post = [Post.model_validate(post) for post in r.json()]
    return post

def create_post(client: httpx.Client, user_id: int, title:str, body:str) -> Post:
    """
    Creates a new post for a specific user.

    Args:
        user_id (int): The ID of the user for whom to create the post.
        title (str): The title of the post.
        body (str): The body content of the post.

    Returns:
        Post: The validated post data
    """
    payload = {
        "userId": user_id,
        "title": title,
        "body": body
    }
    r = client.post("/posts", json=payload)
    r.raise_for_status()
    P = Post.model_validate(r.json())
    return P








