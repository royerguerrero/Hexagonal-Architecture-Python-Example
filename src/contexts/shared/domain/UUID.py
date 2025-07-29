import uuid
from typing import Union


class UUID:
    def __init__(self, value: Union[str, uuid.UUID]):
        self.value = str(value)
        if not self.__ensureIsValid(value):
            return ValueError("Invalid RateId")

    def __ensureIsValid(self, value: Union[str, uuid.UUID]) -> bool:
        try:
            uuid.UUID(str(value))
            return True
        except ValueError:
            return False

    @staticmethod
    def nextId() -> "UUID":
        return UUID(uuid.uuid4())

    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return f"RateId('{self.value}')"

    def __eq__(self, other):
        if isinstance(other, UUID):
            return self.value == other.value
        return False

    def __hash__(self):
        return hash(self.value)
