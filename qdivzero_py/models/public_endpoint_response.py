from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_price_tier_response import ImagePriceTierResponse
    from ..models.public_endpoint_price_response import PublicEndpointPriceResponse


T = TypeVar("T", bound="PublicEndpointResponse")


@_attrs_define
class PublicEndpointResponse:
    """
    Attributes:
        image_price_tiers_eur (list[ImagePriceTierResponse] | Unset):
        name (str | Unset):
        price (PublicEndpointPriceResponse | Unset):
        region (str | Unset):
    """

    image_price_tiers_eur: list[ImagePriceTierResponse] | Unset = UNSET
    name: str | Unset = UNSET
    price: PublicEndpointPriceResponse | Unset = UNSET
    region: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        image_price_tiers_eur: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.image_price_tiers_eur, Unset):
            image_price_tiers_eur = []
            for image_price_tiers_eur_item_data in self.image_price_tiers_eur:
                image_price_tiers_eur_item = image_price_tiers_eur_item_data.to_dict()
                image_price_tiers_eur.append(image_price_tiers_eur_item)

        name = self.name

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if image_price_tiers_eur is not UNSET:
            field_dict["image_price_tiers_eur"] = image_price_tiers_eur
        if name is not UNSET:
            field_dict["name"] = name
        if price is not UNSET:
            field_dict["price"] = price
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_price_tier_response import ImagePriceTierResponse
        from ..models.public_endpoint_price_response import PublicEndpointPriceResponse

        d = dict(src_dict)
        _image_price_tiers_eur = d.pop("image_price_tiers_eur", UNSET)
        image_price_tiers_eur: list[ImagePriceTierResponse] | Unset = UNSET
        if _image_price_tiers_eur is not UNSET:
            image_price_tiers_eur = []
            for image_price_tiers_eur_item_data in _image_price_tiers_eur:
                image_price_tiers_eur_item = ImagePriceTierResponse.from_dict(image_price_tiers_eur_item_data)

                image_price_tiers_eur.append(image_price_tiers_eur_item)

        name = d.pop("name", UNSET)

        _price = d.pop("price", UNSET)
        price: PublicEndpointPriceResponse | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = PublicEndpointPriceResponse.from_dict(_price)

        region = d.pop("region", UNSET)

        public_endpoint_response = cls(
            image_price_tiers_eur=image_price_tiers_eur,
            name=name,
            price=price,
            region=region,
        )

        public_endpoint_response.additional_properties = d
        return public_endpoint_response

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
