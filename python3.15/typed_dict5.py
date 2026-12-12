from typing import Never, TypedDict


class User(TypedDict, extra_items=str):
    id: int
    name: str
    surname: str


u1: User = {
        "id": 42,
        "name": "John",
        "surname": "Doe",
        "note": "N/A",
        }


del u1["note"]
print(u1)
