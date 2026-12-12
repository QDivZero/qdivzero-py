from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_health_status_status import ServiceHealthStatusStatus

if TYPE_CHECKING:
    from ..models.service_health_status_checks import ServiceHealthStatusChecks


T = TypeVar("T", bound="ServiceHealthStatus")


@_attrs_define
class ServiceHealthStatus:
    """
    Attributes:
        checks (ServiceHealthStatusChecks): gRPC call status under grpc, plus dependency statuses using local dependency
            names. Business-service aliases are omitted.
        latency_ms (int): Elapsed time for the service health call, in milliseconds. Zero for unconfigured services.
        status (ServiceHealthStatusStatus): DOWN for a failed dependency or RPC failure/timeout; UNKNOWN when standard
            health is unsupported or the overall snapshot is missing/invalid; DISABLED for an unconfigured optional service.
    """

    checks: ServiceHealthStatusChecks
    latency_ms: int
    status: ServiceHealthStatusStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = self.checks.to_dict()

        latency_ms = self.latency_ms

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks": checks,
                "latency_ms": latency_ms,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_health_status_checks import ServiceHealthStatusChecks

        d = dict(src_dict)
        checks = ServiceHealthStatusChecks.from_dict(d.pop("checks"))

        latency_ms = d.pop("latency_ms")

        status = ServiceHealthStatusStatus(d.pop("status"))

        service_health_status = cls(
            checks=checks,
            latency_ms=latency_ms,
            status=status,
        )

        service_health_status.additional_properties = d
        return service_health_status

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
