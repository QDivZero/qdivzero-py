from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CellgemmaPerturbation")


@_attrs_define
class CellgemmaPerturbation:
    """
    Attributes:
        gene (str | Unset):
        name (str | Unset):
        smiles (str | Unset):
    """

    gene: str | Unset = UNSET
    name: str | Unset = UNSET
    smiles: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gene = self.gene

        name = self.name

        smiles = self.smiles

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gene is not UNSET:
            field_dict["gene"] = gene
        if name is not UNSET:
            field_dict["name"] = name
        if smiles is not UNSET:
            field_dict["smiles"] = smiles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gene = d.pop("gene", UNSET)

        name = d.pop("name", UNSET)

        smiles = d.pop("smiles", UNSET)

        cellgemma_perturbation = cls(
            gene=gene,
            name=name,
            smiles=smiles,
        )

        cellgemma_perturbation.additional_properties = d
        return cellgemma_perturbation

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
