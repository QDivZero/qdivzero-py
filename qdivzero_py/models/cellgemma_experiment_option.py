from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_preset import CellgemmaPreset


T = TypeVar("T", bound="CellgemmaExperimentOption")


@_attrs_define
class CellgemmaExperimentOption:
    """
    Attributes:
        cell_index (int | Unset):
        cell_line (str | Unset):
        concentration_um (float | Unset):
        dataset (str | Unset):
        gene_count (int | Unset):
        kind (str | Unset):
        model (str | Unset):
        presets (list[CellgemmaPreset] | Unset):
    """

    cell_index: int | Unset = UNSET
    cell_line: str | Unset = UNSET
    concentration_um: float | Unset = UNSET
    dataset: str | Unset = UNSET
    gene_count: int | Unset = UNSET
    kind: str | Unset = UNSET
    model: str | Unset = UNSET
    presets: list[CellgemmaPreset] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cell_index = self.cell_index

        cell_line = self.cell_line

        concentration_um = self.concentration_um

        dataset = self.dataset

        gene_count = self.gene_count

        kind = self.kind

        model = self.model

        presets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.presets, Unset):
            presets = []
            for presets_item_data in self.presets:
                presets_item = presets_item_data.to_dict()
                presets.append(presets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cell_index is not UNSET:
            field_dict["cell_index"] = cell_index
        if cell_line is not UNSET:
            field_dict["cell_line"] = cell_line
        if concentration_um is not UNSET:
            field_dict["concentration_um"] = concentration_um
        if dataset is not UNSET:
            field_dict["dataset"] = dataset
        if gene_count is not UNSET:
            field_dict["gene_count"] = gene_count
        if kind is not UNSET:
            field_dict["kind"] = kind
        if model is not UNSET:
            field_dict["model"] = model
        if presets is not UNSET:
            field_dict["presets"] = presets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_preset import CellgemmaPreset

        d = dict(src_dict)
        cell_index = d.pop("cell_index", UNSET)

        cell_line = d.pop("cell_line", UNSET)

        concentration_um = d.pop("concentration_um", UNSET)

        dataset = d.pop("dataset", UNSET)

        gene_count = d.pop("gene_count", UNSET)

        kind = d.pop("kind", UNSET)

        model = d.pop("model", UNSET)

        _presets = d.pop("presets", UNSET)
        presets: list[CellgemmaPreset] | Unset = UNSET
        if _presets is not UNSET:
            presets = []
            for presets_item_data in _presets:
                presets_item = CellgemmaPreset.from_dict(presets_item_data)

                presets.append(presets_item)

        cellgemma_experiment_option = cls(
            cell_index=cell_index,
            cell_line=cell_line,
            concentration_um=concentration_um,
            dataset=dataset,
            gene_count=gene_count,
            kind=kind,
            model=model,
            presets=presets,
        )

        cellgemma_experiment_option.additional_properties = d
        return cellgemma_experiment_option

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
