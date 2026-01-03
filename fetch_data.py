from __future__ import annotations
from dataclasses import dataclass
from typing import (
    Any,
    Callable,
    Generic,
    Mapping,
    TypeAlias,
    TypeVar,
)
import asyncio


T = TypeVar("T")


@dataclass
class User:
    id: int
    name: str


def parse_user(data: Mapping[str, Any]) -> User:
    return User(**data)


@dataclass(frozen=True, slots=True)
class SuccessResponse(Generic[T]):
    data: T


class FetchDataError(RuntimeError):
    pass


RawResponse: TypeAlias = Mapping[str, Any]


def get_mock_user_data() -> RawResponse:
    return {"id": 12345, "name": "Some user name"}


async def fetch_data(
    *,
    url: str,
    params: Mapping[str, Any] | None = None,
    headers: Mapping[str, str] | None = None,
    parser: Callable[[RawResponse], T],
) -> T:
    _ = (url, params, headers)

    raw_user_data = get_mock_user_data()
    json_response = SuccessResponse(data=raw_user_data)

    if not json_response.data:
        raise FetchDataError("User data could not be fetched")

    return parser(json_response.data)


async def main() -> None:
    try:
        user = await fetch_data(url="...", parser=parse_user)
        print(user)
    except FetchDataError as err:
        print(err)


if __name__ == "__main__":
    asyncio.run(main())
