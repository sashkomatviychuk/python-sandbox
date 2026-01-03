from typing import List
import requests
from pydantic import BaseModel


API_URL = "http://myapi.com/"


class User(BaseModel):
    id: int
    name: str


class UsersResponse(BaseModel):
    data: List[User]


def fetch_users() -> List[User]:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()

    users_response = UsersResponse.model_validate(response.json())

    return users_response.data
