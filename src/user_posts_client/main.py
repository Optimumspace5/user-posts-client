import httpx
from user_posts_client.client import get_user, get_posts, create_post
from pydantic import ValidationError
import logging

logger = logging.getLogger(__name__)

def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logger.info("Application started.")
    user_id = 999
    headers = {
            "Accept": "application/json",
            "User-Agent": "user-posts-client/1.0"
        }
    timeout = httpx.Timeout(
         connect=3.0,
            read=10.0,
            write=10.0,
            pool=10.0
    )
    with httpx.Client(base_url="https://jsonplaceholder.typicode.com", headers=headers, timeout=timeout) as client:
        try:
            user_data = get_user(client, user_id)
            user_posts = get_posts(client, user_id)
            print(f"User Data: {user_data}")
            print(f"User Posts: {user_posts}")

            # Create a new post
            new_post = create_post(client, user_id, "Hello", "my first post")
            print(f"Created Post: {new_post}")
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                logger.error("Requested resource not found")
            else:
                logger.error("HTTP request failed: %s", e.response.status_code)
            return
        except httpx.TimeoutException:
            logger.error("Request timed out.")
            return
        except httpx.RequestError:
            logger.error("Unable to communicate with the server.")
            return
        except ValidationError as e:
            logger.error("Received invalid data from the server: %s validation errors.", e.error_count())
            return




if __name__ == "__main__":
    main()
