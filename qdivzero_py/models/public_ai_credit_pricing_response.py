from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.public_ai_credit_pricing_model import PublicAICreditPricingModel
    from ..models.public_ai_credit_pricing_service import PublicAICreditPricingService


T = TypeVar("T", bound="PublicAICreditPricingResponse")


@_attrs_define
class PublicAICreditPricingResponse:
    """
    Attributes:
        models (list[PublicAICreditPricingModel] | Unset):
        services (list[PublicAICreditPricingService] | Unset):
        updated_at (str | Unset):
        version (int | Unset):
    """

    models: list[PublicAICreditPricingModel] | Unset = UNSET
    services: list[PublicAICreditPricingService] | Unset = UNSET
    updated_at: str | Unset = UNSET
    version: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        models: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = []
            for models_item_data in self.models:
                models_item = models_item_data.to_dict()
                models.append(models_item)

        services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)

        updated_at = self.updated_at

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if models is not UNSET:
            field_dict["models"] = models
        if services is not UNSET:
            field_dict["services"] = services
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.public_ai_credit_pricing_model import PublicAICreditPricingModel
        from ..models.public_ai_credit_pricing_service import PublicAICreditPricingService

        d = dict(src_dict)
        _models = d.pop("models", UNSET)
        models: list[PublicAICreditPricingModel] | Unset = UNSET
        if _models is not UNSET:
            models = []
            for models_item_data in _models:
                models_item = PublicAICreditPricingModel.from_dict(models_item_data)

                models.append(models_item)

        _services = d.pop("services", UNSET)
        services: list[PublicAICreditPricingService] | Unset = UNSET
        if _services is not UNSET:
            services = []
            for services_item_data in _services:
                services_item = PublicAICreditPricingService.from_dict(services_item_data)

                services.append(services_item)

        updated_at = d.pop("updated_at", UNSET)

        version = d.pop("version", UNSET)

        public_ai_credit_pricing_response = cls(
            models=models,
            services=services,
            updated_at=updated_at,
            version=version,
        )

        public_ai_credit_pricing_response.additional_properties = d
        return public_ai_credit_pricing_response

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
