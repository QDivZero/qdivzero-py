from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CellgemmaGeneExpression")


@_attrs_define
class CellgemmaGeneExpression:
    """
    Attributes:
        baseline_expression (float | Unset):
        control_expression (float | Unset):
        delta_log_expression (float | Unset):
        gene (str | Unset):
        mean_shift (float | Unset):
        model_emitted (bool | Unset):
        model_residual (float | Unset):
        predicted_expression (float | Unset):
    """

    baseline_expression: float | Unset = UNSET
    control_expression: float | Unset = UNSET
    delta_log_expression: float | Unset = UNSET
    gene: str | Unset = UNSET
    mean_shift: float | Unset = UNSET
    model_emitted: bool | Unset = UNSET
    model_residual: float | Unset = UNSET
    predicted_expression: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        baseline_expression = self.baseline_expression

        control_expression = self.control_expression

        delta_log_expression = self.delta_log_expression

        gene = self.gene

        mean_shift = self.mean_shift

        model_emitted = self.model_emitted

        model_residual = self.model_residual

        predicted_expression = self.predicted_expression

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if baseline_expression is not UNSET:
            field_dict["baseline_expression"] = baseline_expression
        if control_expression is not UNSET:
            field_dict["control_expression"] = control_expression
        if delta_log_expression is not UNSET:
            field_dict["delta_log_expression"] = delta_log_expression
        if gene is not UNSET:
            field_dict["gene"] = gene
        if mean_shift is not UNSET:
            field_dict["mean_shift"] = mean_shift
        if model_emitted is not UNSET:
            field_dict["model_emitted"] = model_emitted
        if model_residual is not UNSET:
            field_dict["model_residual"] = model_residual
        if predicted_expression is not UNSET:
            field_dict["predicted_expression"] = predicted_expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        baseline_expression = d.pop("baseline_expression", UNSET)

        control_expression = d.pop("control_expression", UNSET)

        delta_log_expression = d.pop("delta_log_expression", UNSET)

        gene = d.pop("gene", UNSET)

        mean_shift = d.pop("mean_shift", UNSET)

        model_emitted = d.pop("model_emitted", UNSET)

        model_residual = d.pop("model_residual", UNSET)

        predicted_expression = d.pop("predicted_expression", UNSET)

        cellgemma_gene_expression = cls(
            baseline_expression=baseline_expression,
            control_expression=control_expression,
            delta_log_expression=delta_log_expression,
            gene=gene,
            mean_shift=mean_shift,
            model_emitted=model_emitted,
            model_residual=model_residual,
            predicted_expression=predicted_expression,
        )

        cellgemma_gene_expression.additional_properties = d
        return cellgemma_gene_expression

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
