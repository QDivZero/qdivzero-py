from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CellGemmaPredictionRequest")


@_attrs_define
class CellGemmaPredictionRequest:
    """
    Attributes:
        model (str): Account-owned CellGemma deployment UUID.
        concentration_um (float | Unset):
        include_profile (bool | Unset):
        name (str | Unset):
        smiles (str | Unset):
        target_genes (list[str] | Unset):
    """

    model: str
    concentration_um: float | Unset = UNSET
    include_profile: bool | Unset = UNSET
    name: str | Unset = UNSET
    smiles: str | Unset = UNSET
    target_genes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        concentration_um = self.concentration_um

        include_profile = self.include_profile

        name = self.name

        smiles = self.smiles

        target_genes: list[str] | Unset = UNSET
        if not isinstance(self.target_genes, Unset):
            target_genes = self.target_genes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "model": model,
            }
        )
        if concentration_um is not UNSET:
            field_dict["concentration_um"] = concentration_um
        if include_profile is not UNSET:
            field_dict["include_profile"] = include_profile
        if name is not UNSET:
            field_dict["name"] = name
        if smiles is not UNSET:
            field_dict["smiles"] = smiles
        if target_genes is not UNSET:
            field_dict["target_genes"] = target_genes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        model = d.pop("model")

        concentration_um = d.pop("concentration_um", UNSET)

        include_profile = d.pop("include_profile", UNSET)

        name = d.pop("name", UNSET)

        smiles = d.pop("smiles", UNSET)

        target_genes = cast(list[str], d.pop("target_genes", UNSET))

        cell_gemma_prediction_request = cls(
            model=model,
            concentration_um=concentration_um,
            include_profile=include_profile,
            name=name,
            smiles=smiles,
            target_genes=target_genes,
        )

        cell_gemma_prediction_request.additional_properties = d
        return cell_gemma_prediction_request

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
