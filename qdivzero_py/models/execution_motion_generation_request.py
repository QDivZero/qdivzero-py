from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_motion_generation_request_constraints_item import (
        ExecutionMotionGenerationRequestConstraintsItem,
    )


T = TypeVar("T", bound="ExecutionMotionGenerationRequest")


@_attrs_define
class ExecutionMotionGenerationRequest:
    """
    Attributes:
        model (str):  Example: animator.
        constraints (list[ExecutionMotionGenerationRequestConstraintsItem] | Unset):
        frames (int | Unset):  Default: 120.
        prompt (str | Unset):  Example: A person walks forward and turns left..
        seed (int | Unset):
    """

    model: str
    constraints: list[ExecutionMotionGenerationRequestConstraintsItem] | Unset = UNSET
    frames: int | Unset = 120
    prompt: str | Unset = UNSET
    seed: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        constraints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.constraints, Unset):
            constraints = []
            for constraints_item_data in self.constraints:
                constraints_item = constraints_item_data.to_dict()
                constraints.append(constraints_item)

        frames = self.frames

        prompt = self.prompt

        seed = self.seed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "model": model,
            }
        )
        if constraints is not UNSET:
            field_dict["constraints"] = constraints
        if frames is not UNSET:
            field_dict["frames"] = frames
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if seed is not UNSET:
            field_dict["seed"] = seed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_motion_generation_request_constraints_item import (
            ExecutionMotionGenerationRequestConstraintsItem,
        )

        d = dict(src_dict)
        model = d.pop("model")

        _constraints = d.pop("constraints", UNSET)
        constraints: list[ExecutionMotionGenerationRequestConstraintsItem] | Unset = UNSET
        if _constraints is not UNSET:
            constraints = []
            for constraints_item_data in _constraints:
                constraints_item = ExecutionMotionGenerationRequestConstraintsItem.from_dict(constraints_item_data)

                constraints.append(constraints_item)

        frames = d.pop("frames", UNSET)

        prompt = d.pop("prompt", UNSET)

        seed = d.pop("seed", UNSET)

        execution_motion_generation_request = cls(
            model=model,
            constraints=constraints,
            frames=frames,
            prompt=prompt,
            seed=seed,
        )

        execution_motion_generation_request.additional_properties = d
        return execution_motion_generation_request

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
