from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecutionMotionGenerationResponse")


@_attrs_define
class ExecutionMotionGenerationResponse:
    """
    Attributes:
        bvh (str | Unset):
        fps (int | Unset):  Example: 30.
        frames (int | Unset):
        model (str | Unset):
        seed (int | Unset):
    """

    bvh: str | Unset = UNSET
    fps: int | Unset = UNSET
    frames: int | Unset = UNSET
    model: str | Unset = UNSET
    seed: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bvh = self.bvh

        fps = self.fps

        frames = self.frames

        model = self.model

        seed = self.seed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bvh is not UNSET:
            field_dict["bvh"] = bvh
        if fps is not UNSET:
            field_dict["fps"] = fps
        if frames is not UNSET:
            field_dict["frames"] = frames
        if model is not UNSET:
            field_dict["model"] = model
        if seed is not UNSET:
            field_dict["seed"] = seed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bvh = d.pop("bvh", UNSET)

        fps = d.pop("fps", UNSET)

        frames = d.pop("frames", UNSET)

        model = d.pop("model", UNSET)

        seed = d.pop("seed", UNSET)

        execution_motion_generation_response = cls(
            bvh=bvh,
            fps=fps,
            frames=frames,
            model=model,
            seed=seed,
        )

        execution_motion_generation_response.additional_properties = d
        return execution_motion_generation_response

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
