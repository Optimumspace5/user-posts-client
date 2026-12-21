import httpx




def get_user(client: httpx.Client, user_id: int) -> dict:
    """
    Fetches user data from the API.

    Args:
        user_id (int): The ID of the user to fetch.

    Returns:
        dict: The user data.
    """
    r = client.get(f"/users/{user_id}")
    r.raise_for_status()
    return r.json()
    # Placeholder implementation - replace with actual API call


def get_posts(client: httpx.Client, user_id: int) -> list[dict[str, int|str]]:
    """
    Fetches posts for a specific user from the API.

    Args:
        user_id (int): The ID of the user whose posts to fetch.

    Returns:
        list[dict[str, int|str]]: The list of posts.
    """

    r = client.get("/posts", params={"userId": user_id})
    r.raise_for_status()
    return r.json()

def create_post(client: httpx.Client, user_id: int, title:str, body:str) -> dict[str, int|str]:
    """
    Creates a new post for a specific user.

    Args:
        user_id (int): The ID of the user for whom to create the post.
        title (str): The title of the post.
        body (str): The body content of the post.

    Returns:
        dict[str, int|str]: The created post data.
    """
    payload = {
        "userId": user_id,
        "title": title,
        "body": body
    }
    r = client.post("/posts", json=payload)
    r.raise_for_status()
    return r.json()








