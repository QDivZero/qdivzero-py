from enum import StrEnum


class PostV1ResponsesCompactXParanoidMode(StrEnum):
    MASK = "mask"
    REDACTED = "redacted"

    def __str__(self) -> str:
        return str(self.value)
