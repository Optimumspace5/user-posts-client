import json
from sys import exc_info

import httpx
import pytest
from pydantic import ValidationError

from user_posts_client.client import create_post, get_posts, get_user


def handler(request: httpx.Request) -> httpx.Response:
    """
    A simple HTTP request handler that returns a 200 OK response with a JSON body.

    Args:
        request (httpx.Request): The incoming HTTP request.

    Returns:
        httpx.Response: The HTTP response with status code 200 and a JSON body.
    """
    assert request.method == "GET"
    assert request.url.path == "/posts"
    assert request.url.params["userId"] == "2"
    return httpx.Response(
        status_code=200,
        json=[{"id": 1, "userId": 2, "title": "Hello", "body": "My first post"}],
    )


def create_post_handler(request: httpx.Request) -> httpx.Response:
    """
    A simple HTTP request handler that returns a 201 Created response with a JSON body.

    Args:
        request (httpx.Request): The incoming HTTP request.

    Returns:
        httpx.Response: The HTTP response with status code 201 and a JSON body.
    """
    assert request.method == "POST"
    assert request.url.path == "/posts"
    payload = json.loads(request.content)
    assert payload["userId"] == 2
    assert payload["title"] == "Hello"
    assert payload["body"] == "My first post"
    return httpx.Response(
        status_code=201,
        json={"id": 101, "userId": 2, "title": "Hello", "body": "My first post"},
    )


def not_found_handler(request: httpx.Request) -> httpx.Response:
    """
    A simple HTTP request handler that returns a 404 Not Found response.

    Args:
        request (httpx.Request): The incoming HTTP request.

    Returns:
        httpx.Response: The HTTP response with status code 404.
    """
    return httpx.Response(status_code=404)


def timeout_handler(request: httpx.Request) -> httpx.Response:
    """
    A simple HTTP request handler that simulates a timeout by raising a TimeoutException.

    Args:
        request (httpx.Request): The incoming HTTP request.

    Raises:
        httpx.TimeoutException: Simulates a timeout scenario.
    """
    raise httpx.ReadTimeout("Simulated timeout", request=request)


def test_create_post_success() -> None:
    """
    Test the create_post function to ensure it correctly creates a new post for a specific user.

    This test uses httpx.MockTransport to simulate an HTTP response from the API.
    It verifies that the create_post function returns a Post object with the expected data.

    Raises:
        AssertionError: If the returned post does not match the expected values.
    """
    transport = httpx.MockTransport(create_post_handler)
    with httpx.Client(transport=transport, base_url="https://example.com") as client:
        user_id = 2
        title = "Hello"
        body = "My first post"
        post = create_post(client, user_id, title, body)

        assert post.id == 101
        assert post.userId == 2
        assert post.title == "Hello"
        assert post.body == "My first post"


def invalid_data_handler(request: httpx.Request) -> httpx.Response:
    """
    A simple HTTP request handler that returns a 200 OK response with invalid JSON data.

    Args:
        request (httpx.Request): The incoming HTTP request.

    Returns:
        httpx.Response: The HTTP response with status code 200 and invalid JSON data.
    """
    return httpx.Response(status_code=200, json={"id": 1, "name": "John"})


def test_get_user_invalid_data() -> None:
    """
    Test the get_user function to ensure it raises a ValidationError when the API returns invalid data.

    This test uses httpx.MockTransport to simulate an HTTP response with invalid JSON data.
    It verifies that the get_user function raises a ValidationError when the received data does not conform to the expected schema.

    Raises:
        AssertionError: If the expected ValidationError is not raised.
    """
    transport = httpx.MockTransport(invalid_data_handler)
    with httpx.Client(transport=transport, base_url="https://example.com") as client:
        user_id = 1
        pytest.raises(ValidationError, get_user, client, user_id)


def test_get_user_timeout() -> None:
    """
    Test the get_user function to ensure it raises a TimeoutException when the request times out.

    This test uses httpx.MockTransport to simulate a timeout scenario.
    It verifies that the get_user function raises a TimeoutException when the request takes too long.

    Raises:
        AssertionError: If the expected TimeoutException is not raised.
    """
    transport = httpx.MockTransport(timeout_handler)
    with httpx.Client(transport=transport, base_url="https://example.com") as client:
        user_id = 1
        pytest.raises(httpx.TimeoutException, get_user, client, user_id)


def test_get_user_not_found() -> None:
    """
    Test the get_user function to ensure it raises an HTTPStatusError when the user is not found.

    This test uses httpx.MockTransport to simulate a 404 Not Found response from the API.
    It verifies that the get_user function raises an HTTPStatusError when the user does not exist.

    Raises:
        AssertionError: If the expected HTTPStatusError is not raised.
    """
    transport = httpx.MockTransport(not_found_handler)
    with httpx.Client(transport=transport, base_url="https://example.com") as client:
        user_id = 999
        with pytest.raises(httpx.HTTPStatusError) as exc_info:
            get_user(client, user_id)

        assert exc_info.value.response.status_code == 404


def test_get_posts_success() -> None:
    """
    Test the get_posts function to ensure it correctly fetches posts for a specific user.

    This test uses httpx.MockTransport to simulate an HTTP response from the API.
    It verifies that the get_posts function returns a list of Post objects with the expected data.

    Raises:
        AssertionError: If the returned posts do not match the expected values.
    """
    transport = httpx.MockTransport(handler)
    with httpx.Client(transport=transport, base_url="https://example.com") as client:
        user_id = 2
        posts = get_posts(client, user_id)

        assert len(posts) == 1
        assert posts[0].id == 1
        assert posts[0].userId == 2
        assert posts[0].title == "Hello"
        assert posts[0].body == "My first post"
