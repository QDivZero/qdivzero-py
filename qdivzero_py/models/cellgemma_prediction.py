from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_gene_change import CellgemmaGeneChange
    from ..models.cellgemma_gene_expression import CellgemmaGeneExpression


T = TypeVar("T", bound="CellgemmaPrediction")


@_attrs_define
class CellgemmaPrediction:
    """
    Attributes:
        cell_index (int | Unset):
        cell_line (str | Unset):
        completion_truncated (bool | Unset):
        concentration_um (float | Unset):
        control_id (str | Unset):
        control_source (str | Unset):
        dataset (str | Unset):
        expression_profile (list[CellgemmaGeneExpression] | Unset):
        genes (list[CellgemmaGeneChange] | Unset):
        model (str | Unset):
        preset (str | Unset):
        target_expression (list[CellgemmaGeneExpression] | Unset):
    """

    cell_index: int | Unset = UNSET
    cell_line: str | Unset = UNSET
    completion_truncated: bool | Unset = UNSET
    concentration_um: float | Unset = UNSET
    control_id: str | Unset = UNSET
    control_source: str | Unset = UNSET
    dataset: str | Unset = UNSET
    expression_profile: list[CellgemmaGeneExpression] | Unset = UNSET
    genes: list[CellgemmaGeneChange] | Unset = UNSET
    model: str | Unset = UNSET
    preset: str | Unset = UNSET
    target_expression: list[CellgemmaGeneExpression] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cell_index = self.cell_index

        cell_line = self.cell_line

        completion_truncated = self.completion_truncated

        concentration_um = self.concentration_um

        control_id = self.control_id

        control_source = self.control_source

        dataset = self.dataset

        expression_profile: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.expression_profile, Unset):
            expression_profile = []
            for expression_profile_item_data in self.expression_profile:
                expression_profile_item = expression_profile_item_data.to_dict()
                expression_profile.append(expression_profile_item)

        genes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.genes, Unset):
            genes = []
            for genes_item_data in self.genes:
                genes_item = genes_item_data.to_dict()
                genes.append(genes_item)

        model = self.model

        preset = self.preset

        target_expression: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.target_expression, Unset):
            target_expression = []
            for target_expression_item_data in self.target_expression:
                target_expression_item = target_expression_item_data.to_dict()
                target_expression.append(target_expression_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cell_index is not UNSET:
            field_dict["cell_index"] = cell_index
        if cell_line is not UNSET:
            field_dict["cell_line"] = cell_line
        if completion_truncated is not UNSET:
            field_dict["completion_truncated"] = completion_truncated
        if concentration_um is not UNSET:
            field_dict["concentration_um"] = concentration_um
        if control_id is not UNSET:
            field_dict["control_id"] = control_id
        if control_source is not UNSET:
            field_dict["control_source"] = control_source
        if dataset is not UNSET:
            field_dict["dataset"] = dataset
        if expression_profile is not UNSET:
            field_dict["expression_profile"] = expression_profile
        if genes is not UNSET:
            field_dict["genes"] = genes
        if model is not UNSET:
            field_dict["model"] = model
        if preset is not UNSET:
            field_dict["preset"] = preset
        if target_expression is not UNSET:
            field_dict["target_expression"] = target_expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_gene_change import CellgemmaGeneChange
        from ..models.cellgemma_gene_expression import CellgemmaGeneExpression

        d = dict(src_dict)
        cell_index = d.pop("cell_index", UNSET)

        cell_line = d.pop("cell_line", UNSET)

        completion_truncated = d.pop("completion_truncated", UNSET)

        concentration_um = d.pop("concentration_um", UNSET)

        control_id = d.pop("control_id", UNSET)

        control_source = d.pop("control_source", UNSET)

        dataset = d.pop("dataset", UNSET)

        _expression_profile = d.pop("expression_profile", UNSET)
        expression_profile: list[CellgemmaGeneExpression] | Unset = UNSET
        if _expression_profile is not UNSET:
            expression_profile = []
            for expression_profile_item_data in _expression_profile:
                expression_profile_item = CellgemmaGeneExpression.from_dict(expression_profile_item_data)

                expression_profile.append(expression_profile_item)

        _genes = d.pop("genes", UNSET)
        genes: list[CellgemmaGeneChange] | Unset = UNSET
        if _genes is not UNSET:
            genes = []
            for genes_item_data in _genes:
                genes_item = CellgemmaGeneChange.from_dict(genes_item_data)

                genes.append(genes_item)

        model = d.pop("model", UNSET)

        preset = d.pop("preset", UNSET)

        _target_expression = d.pop("target_expression", UNSET)
        target_expression: list[CellgemmaGeneExpression] | Unset = UNSET
        if _target_expression is not UNSET:
            target_expression = []
            for target_expression_item_data in _target_expression:
                target_expression_item = CellgemmaGeneExpression.from_dict(target_expression_item_data)

                target_expression.append(target_expression_item)

        cellgemma_prediction = cls(
            cell_index=cell_index,
            cell_line=cell_line,
            completion_truncated=completion_truncated,
            concentration_um=concentration_um,
            control_id=control_id,
            control_source=control_source,
            dataset=dataset,
            expression_profile=expression_profile,
            genes=genes,
            model=model,
            preset=preset,
            target_expression=target_expression,
        )

        cellgemma_prediction.additional_properties = d
        return cellgemma_prediction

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
