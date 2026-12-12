from enum import StrEnum


class ServiceHealthStatusStatus(StrEnum):
    DISABLED = "DISABLED"
    DOWN = "DOWN"
    UNKNOWN = "UNKNOWN"
    UP = "UP"

    def __str__(self) -> str:
        return str(self.value)
