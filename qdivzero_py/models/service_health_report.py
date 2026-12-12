from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_health_report_status import ServiceHealthReportStatus

if TYPE_CHECKING:
    from ..models.service_health_report_services import ServiceHealthReportServices


T = TypeVar("T", bound="ServiceHealthReport")


@_attrs_define
class ServiceHealthReport:
    """
    Attributes:
        services (ServiceHealthReportServices):
        status (ServiceHealthReportStatus): UP only when every configured service is UP. Optional unconfigured services
            are DISABLED and do not affect the aggregate.
    """

    services: ServiceHealthReportServices
    status: ServiceHealthReportStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        services = self.services.to_dict()

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "services": services,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_health_report_services import ServiceHealthReportServices

        d = dict(src_dict)
        services = ServiceHealthReportServices.from_dict(d.pop("services"))

        status = ServiceHealthReportStatus(d.pop("status"))

        service_health_report = cls(
            services=services,
            status=status,
        )

        service_health_report.additional_properties = d
        return service_health_report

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
