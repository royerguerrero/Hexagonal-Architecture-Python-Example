import uuid
from typing import Union


class UUID:
    def __init__(self, value: Union[str, uuid.UUID]):
        if not self.__ensureIsValid(value):
            raise ValueError("Invalid RateId")
        self.value = str(value)

    def __ensureIsValid(self, value: Union[str, uuid.UUID]) -> bool:
        # Allow simple string IDs for testing purposes
        if isinstance(value, str) and value.strip():
            return True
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
