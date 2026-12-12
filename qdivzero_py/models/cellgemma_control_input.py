from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_control_input_expression import CellgemmaControlInputExpression


T = TypeVar("T", bound="CellgemmaControlInput")


@_attrs_define
class CellgemmaControlInput:
    """
    Attributes:
        cell_line (str | Unset):
        expression (CellgemmaControlInputExpression | Unset):
        id (str | Unset):
    """

    cell_line: str | Unset = UNSET
    expression: CellgemmaControlInputExpression | Unset = UNSET
    id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cell_line = self.cell_line

        expression: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expression, Unset):
            expression = self.expression.to_dict()

        id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cell_line is not UNSET:
            field_dict["cell_line"] = cell_line
        if expression is not UNSET:
            field_dict["expression"] = expression
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_control_input_expression import CellgemmaControlInputExpression

        d = dict(src_dict)
        cell_line = d.pop("cell_line", UNSET)

        _expression = d.pop("expression", UNSET)
        expression: CellgemmaControlInputExpression | Unset
        if isinstance(_expression, Unset):
            expression = UNSET
        else:
            expression = CellgemmaControlInputExpression.from_dict(_expression)

        id = d.pop("id", UNSET)

        cellgemma_control_input = cls(
            cell_line=cell_line,
            expression=expression,
            id=id,
        )

        cellgemma_control_input.additional_properties = d
        return cellgemma_control_input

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
