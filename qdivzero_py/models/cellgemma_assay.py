from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_control_option import CellgemmaControlOption


T = TypeVar("T", bound="CellgemmaAssay")


@_attrs_define
class CellgemmaAssay:
    """
    Attributes:
        controls (list[CellgemmaControlOption] | Unset):
        gene_count (int | Unset):
        id (str | Unset):
        kind (str | Unset):
        label (str | Unset):
        max_perturbations (int | Unset):
        normalization_depth (int | Unset):
    """

    controls: list[CellgemmaControlOption] | Unset = UNSET
    gene_count: int | Unset = UNSET
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    label: str | Unset = UNSET
    max_perturbations: int | Unset = UNSET
    normalization_depth: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        controls: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.controls, Unset):
            controls = []
            for controls_item_data in self.controls:
                controls_item = controls_item_data.to_dict()
                controls.append(controls_item)

        gene_count = self.gene_count

        id = self.id

        kind = self.kind

        label = self.label

        max_perturbations = self.max_perturbations

        normalization_depth = self.normalization_depth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if controls is not UNSET:
            field_dict["controls"] = controls
        if gene_count is not UNSET:
            field_dict["gene_count"] = gene_count
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if label is not UNSET:
            field_dict["label"] = label
        if max_perturbations is not UNSET:
            field_dict["max_perturbations"] = max_perturbations
        if normalization_depth is not UNSET:
            field_dict["normalization_depth"] = normalization_depth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_control_option import CellgemmaControlOption

        d = dict(src_dict)
        _controls = d.pop("controls", UNSET)
        controls: list[CellgemmaControlOption] | Unset = UNSET
        if _controls is not UNSET:
            controls = []
            for controls_item_data in _controls:
                controls_item = CellgemmaControlOption.from_dict(controls_item_data)

                controls.append(controls_item)

        gene_count = d.pop("gene_count", UNSET)

        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        label = d.pop("label", UNSET)

        max_perturbations = d.pop("max_perturbations", UNSET)

        normalization_depth = d.pop("normalization_depth", UNSET)

        cellgemma_assay = cls(
            controls=controls,
            gene_count=gene_count,
            id=id,
            kind=kind,
            label=label,
            max_perturbations=max_perturbations,
            normalization_depth=normalization_depth,
        )

        cellgemma_assay.additional_properties = d
        return cellgemma_assay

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
