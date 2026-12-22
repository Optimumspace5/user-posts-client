from user_posts_client.models import Post
import pytest
from pydantic import ValidationError

@pytest.fixture
def valid_post_data():
    return {
        "id": 1,
        "userId": 2,
        "title": "Hello",
        "body": "My first post"
    }

def test_valid_post(valid_post_data: dict[str, int | str]) -> None:
    post = Post.model_validate(valid_post_data)
    assert post.id == 1
    assert post.userId == 2
    assert post.title == "Hello"
    assert post.body == "My first post"

@pytest.mark.parametrize(
    "field, invalid_value",
    [
        ("id", -1),
        ("id", 0),
        ("userId", 0),
        ("title", ""),
        ("title", "a" * 201),
        ("body", "")
    ]
)
def test_invalid_post(valid_post_data: dict[str, int | str], field: str, invalid_value: int | str) -> None:
    post_data = valid_post_data
    post_data[field] = invalid_value

    with pytest.raises(ValidationError):
        Post.model_validate(post_data)
