from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CellGemmaAssayGenes")


@_attrs_define
class CellGemmaAssayGenes:
    """
    Attributes:
        assay (str | Unset):
        genes (list[str] | Unset):
    """

    assay: str | Unset = UNSET
    genes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assay = self.assay

        genes: list[str] | Unset = UNSET
        if not isinstance(self.genes, Unset):
            genes = self.genes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if assay is not UNSET:
            field_dict["assay"] = assay
        if genes is not UNSET:
            field_dict["genes"] = genes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assay = d.pop("assay", UNSET)

        genes = cast(list[str], d.pop("genes", UNSET))

        cell_gemma_assay_genes = cls(
            assay=assay,
            genes=genes,
        )

        cell_gemma_assay_genes.additional_properties = d
        return cell_gemma_assay_genes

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
