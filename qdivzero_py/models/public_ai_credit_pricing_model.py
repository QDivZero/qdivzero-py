from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_price_tier_response import ImagePriceTierResponse


T = TypeVar("T", bound="PublicAICreditPricingModel")


@_attrs_define
class PublicAICreditPricingModel:
    """
    Attributes:
        audio_per_hour (float | Unset):
        cached_input_per_million (float | Unset):
        execution_priced (bool | Unset):
        image_price_tiers (list[ImagePriceTierResponse] | Unset):
        included (bool | Unset):
        input_per_million (float | Unset):
        model (str | Unset):
        name (str | Unset):
        output_per_million (float | Unset):
        plan_codes (list[str] | Unset):
        region (str | Unset):
        video_480p_per_second (float | Unset):
        video_768p_per_second (float | Unset):
    """

    audio_per_hour: float | Unset = UNSET
    cached_input_per_million: float | Unset = UNSET
    execution_priced: bool | Unset = UNSET
    image_price_tiers: list[ImagePriceTierResponse] | Unset = UNSET
    included: bool | Unset = UNSET
    input_per_million: float | Unset = UNSET
    model: str | Unset = UNSET
    name: str | Unset = UNSET
    output_per_million: float | Unset = UNSET
    plan_codes: list[str] | Unset = UNSET
    region: str | Unset = UNSET
    video_480p_per_second: float | Unset = UNSET
    video_768p_per_second: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_per_hour = self.audio_per_hour

        cached_input_per_million = self.cached_input_per_million

        execution_priced = self.execution_priced

        image_price_tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.image_price_tiers, Unset):
            image_price_tiers = []
            for image_price_tiers_item_data in self.image_price_tiers:
                image_price_tiers_item = image_price_tiers_item_data.to_dict()
                image_price_tiers.append(image_price_tiers_item)

        included = self.included

        input_per_million = self.input_per_million

        model = self.model

        name = self.name

        output_per_million = self.output_per_million

        plan_codes: list[str] | Unset = UNSET
        if not isinstance(self.plan_codes, Unset):
            plan_codes = self.plan_codes

        region = self.region

        video_480p_per_second = self.video_480p_per_second

        video_768p_per_second = self.video_768p_per_second

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_per_hour is not UNSET:
            field_dict["audio_per_hour"] = audio_per_hour
        if cached_input_per_million is not UNSET:
            field_dict["cached_input_per_million"] = cached_input_per_million
        if execution_priced is not UNSET:
            field_dict["execution_priced"] = execution_priced
        if image_price_tiers is not UNSET:
            field_dict["image_price_tiers"] = image_price_tiers
        if included is not UNSET:
            field_dict["included"] = included
        if input_per_million is not UNSET:
            field_dict["input_per_million"] = input_per_million
        if model is not UNSET:
            field_dict["model"] = model
        if name is not UNSET:
            field_dict["name"] = name
        if output_per_million is not UNSET:
            field_dict["output_per_million"] = output_per_million
        if plan_codes is not UNSET:
            field_dict["plan_codes"] = plan_codes
        if region is not UNSET:
            field_dict["region"] = region
        if video_480p_per_second is not UNSET:
            field_dict["video_480p_per_second"] = video_480p_per_second
        if video_768p_per_second is not UNSET:
            field_dict["video_768p_per_second"] = video_768p_per_second

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_price_tier_response import ImagePriceTierResponse

        d = dict(src_dict)
        audio_per_hour = d.pop("audio_per_hour", UNSET)

        cached_input_per_million = d.pop("cached_input_per_million", UNSET)

        execution_priced = d.pop("execution_priced", UNSET)

        _image_price_tiers = d.pop("image_price_tiers", UNSET)
        image_price_tiers: list[ImagePriceTierResponse] | Unset = UNSET
        if _image_price_tiers is not UNSET:
            image_price_tiers = []
            for image_price_tiers_item_data in _image_price_tiers:
                image_price_tiers_item = ImagePriceTierResponse.from_dict(image_price_tiers_item_data)

                image_price_tiers.append(image_price_tiers_item)

        included = d.pop("included", UNSET)

        input_per_million = d.pop("input_per_million", UNSET)

        model = d.pop("model", UNSET)

        name = d.pop("name", UNSET)

        output_per_million = d.pop("output_per_million", UNSET)

        plan_codes = cast(list[str], d.pop("plan_codes", UNSET))

        region = d.pop("region", UNSET)

        video_480p_per_second = d.pop("video_480p_per_second", UNSET)

        video_768p_per_second = d.pop("video_768p_per_second", UNSET)

        public_ai_credit_pricing_model = cls(
            audio_per_hour=audio_per_hour,
            cached_input_per_million=cached_input_per_million,
            execution_priced=execution_priced,
            image_price_tiers=image_price_tiers,
            included=included,
            input_per_million=input_per_million,
            model=model,
            name=name,
            output_per_million=output_per_million,
            plan_codes=plan_codes,
            region=region,
            video_480p_per_second=video_480p_per_second,
            video_768p_per_second=video_768p_per_second,
        )

        public_ai_credit_pricing_model.additional_properties = d
        return public_ai_credit_pricing_model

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
