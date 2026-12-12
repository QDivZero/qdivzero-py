from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_control_input import CellgemmaControlInput
    from ..models.cellgemma_perturbation import CellgemmaPerturbation


T = TypeVar("T", bound="CellGemmaAssayRequest")


@_attrs_define
class CellGemmaAssayRequest:
    """
    Attributes:
        assay (str):
        control (CellgemmaControlInput):
        model (str):
        perturbations (list[CellgemmaPerturbation]):
        include_profile (bool | Unset):
        target_genes (list[str] | Unset):
    """

    assay: str
    control: CellgemmaControlInput
    model: str
    perturbations: list[CellgemmaPerturbation]
    include_profile: bool | Unset = UNSET
    target_genes: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assay = self.assay

        control = self.control.to_dict()

        model = self.model

        perturbations = []
        for perturbations_item_data in self.perturbations:
            perturbations_item = perturbations_item_data.to_dict()
            perturbations.append(perturbations_item)

        include_profile = self.include_profile

        target_genes: list[str] | Unset = UNSET
        if not isinstance(self.target_genes, Unset):
            target_genes = self.target_genes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assay": assay,
                "control": control,
                "model": model,
                "perturbations": perturbations,
            }
        )
        if include_profile is not UNSET:
            field_dict["include_profile"] = include_profile
        if target_genes is not UNSET:
            field_dict["target_genes"] = target_genes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_control_input import CellgemmaControlInput
        from ..models.cellgemma_perturbation import CellgemmaPerturbation

        d = dict(src_dict)
        assay = d.pop("assay")

        control = CellgemmaControlInput.from_dict(d.pop("control"))

        model = d.pop("model")

        perturbations = []
        _perturbations = d.pop("perturbations")
        for perturbations_item_data in _perturbations:
            perturbations_item = CellgemmaPerturbation.from_dict(perturbations_item_data)

            perturbations.append(perturbations_item)

        include_profile = d.pop("include_profile", UNSET)

        target_genes = cast(list[str], d.pop("target_genes", UNSET))

        cell_gemma_assay_request = cls(
            assay=assay,
            control=control,
            model=model,
            perturbations=perturbations,
            include_profile=include_profile,
            target_genes=target_genes,
        )

        cell_gemma_assay_request.additional_properties = d
        return cell_gemma_assay_request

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
