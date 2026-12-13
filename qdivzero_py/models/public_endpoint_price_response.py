from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublicEndpointPriceResponse")


@_attrs_define
class PublicEndpointPriceResponse:
    """
    Attributes:
        audio_per_hour_eur (float | Unset):
        cached_input_per_million_eur (float | Unset):
        execution_per_second_usd (float | Unset):
        input_per_million_eur (float | Unset):
        output_per_million_eur (float | Unset):
        video_480p_per_second_eur (float | Unset):
        video_768p_per_second_eur (float | Unset):
    """

    audio_per_hour_eur: float | Unset = UNSET
    cached_input_per_million_eur: float | Unset = UNSET
    execution_per_second_usd: float | Unset = UNSET
    input_per_million_eur: float | Unset = UNSET
    output_per_million_eur: float | Unset = UNSET
    video_480p_per_second_eur: float | Unset = UNSET
    video_768p_per_second_eur: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        audio_per_hour_eur = self.audio_per_hour_eur

        cached_input_per_million_eur = self.cached_input_per_million_eur

        execution_per_second_usd = self.execution_per_second_usd

        input_per_million_eur = self.input_per_million_eur

        output_per_million_eur = self.output_per_million_eur

        video_480p_per_second_eur = self.video_480p_per_second_eur

        video_768p_per_second_eur = self.video_768p_per_second_eur

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if audio_per_hour_eur is not UNSET:
            field_dict["audio_per_hour_eur"] = audio_per_hour_eur
        if cached_input_per_million_eur is not UNSET:
            field_dict["cached_input_per_million_eur"] = cached_input_per_million_eur
        if execution_per_second_usd is not UNSET:
            field_dict["execution_per_second_usd"] = execution_per_second_usd
        if input_per_million_eur is not UNSET:
            field_dict["input_per_million_eur"] = input_per_million_eur
        if output_per_million_eur is not UNSET:
            field_dict["output_per_million_eur"] = output_per_million_eur
        if video_480p_per_second_eur is not UNSET:
            field_dict["video_480p_per_second_eur"] = video_480p_per_second_eur
        if video_768p_per_second_eur is not UNSET:
            field_dict["video_768p_per_second_eur"] = video_768p_per_second_eur

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        audio_per_hour_eur = d.pop("audio_per_hour_eur", UNSET)

        cached_input_per_million_eur = d.pop("cached_input_per_million_eur", UNSET)

        execution_per_second_usd = d.pop("execution_per_second_usd", UNSET)

        input_per_million_eur = d.pop("input_per_million_eur", UNSET)

        output_per_million_eur = d.pop("output_per_million_eur", UNSET)

        video_480p_per_second_eur = d.pop("video_480p_per_second_eur", UNSET)

        video_768p_per_second_eur = d.pop("video_768p_per_second_eur", UNSET)

        public_endpoint_price_response = cls(
            audio_per_hour_eur=audio_per_hour_eur,
            cached_input_per_million_eur=cached_input_per_million_eur,
            execution_per_second_usd=execution_per_second_usd,
            input_per_million_eur=input_per_million_eur,
            output_per_million_eur=output_per_million_eur,
            video_480p_per_second_eur=video_480p_per_second_eur,
            video_768p_per_second_eur=video_768p_per_second_eur,
        )

        public_endpoint_price_response.additional_properties = d
        return public_endpoint_price_response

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
