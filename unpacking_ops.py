from dataclasses import dataclass
from typing import Dict, Tuple, TypeAlias, TypedDict, Unpack


dict1: Dict[str, str | int] = {"name": "Jonh", "age": 30}
dict2: Dict[str, str] = {"make": "Volvo", "state": "US"}

var1, *rest = dict1

print(var1, rest)

User: TypeAlias = Tuple[str, int]


def print_user(*args: Unpack[User]) -> None:
    print(*args)


print_user("Name", 100)


class CreateUserKwargs(TypedDict):
    name: str
    age: int
    is_active: bool


def create_user(**kwargs: Unpack[CreateUserKwargs]) -> None:
    name: str = kwargs["name"]
    age: int = kwargs["age"]
    is_active: bool = kwargs["is_active"]

    print(f"{name=}, {age=}, {is_active=}")


@dataclass(slots=True)
class CreateUserKwargs2:
    name: str
    age: int
    is_active: bool


def create_user2(kwargs: CreateUserKwargs2) -> None:
    name: str = kwargs.name
    age: int = kwargs.age
    is_active: bool = kwargs.is_active

    print(f"{name=}, {age=}, {is_active=}")


payload: CreateUserKwargs2 = CreateUserKwargs2(age=10, name="Alice", is_active=True)

create_user2(payload)
