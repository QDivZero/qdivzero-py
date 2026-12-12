from enum import StrEnum


class ServiceHealthStatusChecksAdditionalProperty(StrEnum):
    DOWN = "DOWN"
    UNKNOWN = "UNKNOWN"
    UP = "UP"

    def __str__(self) -> str:
        return str(self.value)
