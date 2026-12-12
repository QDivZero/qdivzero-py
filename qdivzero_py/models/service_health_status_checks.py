from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_health_status_checks_additional_property import ServiceHealthStatusChecksAdditionalProperty

T = TypeVar("T", bound="ServiceHealthStatusChecks")


@_attrs_define
class ServiceHealthStatusChecks:
    """gRPC call status under grpc, plus dependency statuses using local dependency names. Business-service aliases are
    omitted.

    """

    additional_properties: dict[str, ServiceHealthStatusChecksAdditionalProperty] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_health_status_checks = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ServiceHealthStatusChecksAdditionalProperty(prop_dict)

            additional_properties[prop_name] = additional_property

        service_health_status_checks.additional_properties = additional_properties
        return service_health_status_checks

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ServiceHealthStatusChecksAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ServiceHealthStatusChecksAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
