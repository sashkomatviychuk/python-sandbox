from dataclasses import dataclass
from typing import Any, Dict, Generic, List, TypeVar
import requests
import asyncio


API_URL = "https://api.mysite.com/users"
TOKEN = ""

T = TypeVar("T")


class TestClass:
    def __del__(self):
        print("Object destroyed")


@dataclass(frozen=True, slots=True)
class User:
    id: int
    name: str

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        return cls(
            id=int(data["id"]),
            name=str(data["name"]),
        )


@dataclass(frozen=True, slots=True)
class SuccessResponse(Generic[T]):
    data: T


@dataclass(
    frozen=True,
    slots=True,
)
class PostRequest:
    name: str


def fetch_users() -> List[User]:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    json_response = response.json()

    return [User.from_dict(item) for item in json_response['data']]


def do_post_request() -> User:
    requestBody: PostRequest = PostRequest(name="John Doe")

    response = requests.post(
        API_URL,
        timeout=10,
        json=requestBody,
        params={"type": "json"},
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    response.raise_for_status()

    json_response = response.json()

    return User.from_dict(json_response["data"])


async def main() -> None:
    obj = TestClass()
    del obj

    users = fetch_users()

    if not users:
        print("No users found")
        return

    for user in users:
        print(f"{user.id}: {user.name}")


if __name__ == "__main__":
    asyncio.run(main())

__all__ = []
