def get_user(user_id: int) -> dict:
    """
    Fetches user data from the API.

    Args:
        user_id (int): The ID of the user to fetch.

    Returns:
        dict: The user data.
    """
    # Placeholder implementation - replace with actual API call
    return {"id": user_id, "name": f"User {user_id}", "email": f"user{user_id}@example.com"}


def get_posts(user_id: int) -> list[dict[str, int|str]]:
    """
    Fetches posts for a specific user from the API.

    Args:
        user_id (int): The ID of the user whose posts to fetch.

    Returns:
        list[dict[str, int|str]]: The list of posts.
    """
    # Placeholder implementation - replace with actual API call
    return [
        {"id": 1, "userId": user_id, "title": f"Post 1 by User {user_id}", "body": f"Content for Post 1 by User {user_id}"},
        {"id": 2, "userId": user_id, "title": f"Post 2 by User {user_id}", "body": f"Content for Post 2 by User {user_id}"}
    ]










