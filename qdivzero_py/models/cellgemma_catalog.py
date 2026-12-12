from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cellgemma_assay import CellgemmaAssay
    from ..models.cellgemma_deployment import CellgemmaDeployment
    from ..models.cellgemma_experiment_option import CellgemmaExperimentOption
    from ..models.cellgemma_preset import CellgemmaPreset


T = TypeVar("T", bound="CellgemmaCatalog")


@_attrs_define
class CellgemmaCatalog:
    """
    Attributes:
        assays (list[CellgemmaAssay] | Unset):
        cell_index (int | Unset):
        cell_line (str | Unset):
        concentration_um (float | Unset):
        dataset (str | Unset):
        deployments (list[CellgemmaDeployment] | Unset):
        experiments (list[CellgemmaExperimentOption] | Unset):
        model (str | Unset):
        presets (list[CellgemmaPreset] | Unset):
        supports_expression_profile (bool | Unset):
    """

    assays: list[CellgemmaAssay] | Unset = UNSET
    cell_index: int | Unset = UNSET
    cell_line: str | Unset = UNSET
    concentration_um: float | Unset = UNSET
    dataset: str | Unset = UNSET
    deployments: list[CellgemmaDeployment] | Unset = UNSET
    experiments: list[CellgemmaExperimentOption] | Unset = UNSET
    model: str | Unset = UNSET
    presets: list[CellgemmaPreset] | Unset = UNSET
    supports_expression_profile: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.assays, Unset):
            assays = []
            for assays_item_data in self.assays:
                assays_item = assays_item_data.to_dict()
                assays.append(assays_item)

        cell_index = self.cell_index

        cell_line = self.cell_line

        concentration_um = self.concentration_um

        dataset = self.dataset

        deployments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deployments, Unset):
            deployments = []
            for deployments_item_data in self.deployments:
                deployments_item = deployments_item_data.to_dict()
                deployments.append(deployments_item)

        experiments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.experiments, Unset):
            experiments = []
            for experiments_item_data in self.experiments:
                experiments_item = experiments_item_data.to_dict()
                experiments.append(experiments_item)

        model = self.model

        presets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.presets, Unset):
            presets = []
            for presets_item_data in self.presets:
                presets_item = presets_item_data.to_dict()
                presets.append(presets_item)

        supports_expression_profile = self.supports_expression_profile

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if assays is not UNSET:
            field_dict["assays"] = assays
        if cell_index is not UNSET:
            field_dict["cell_index"] = cell_index
        if cell_line is not UNSET:
            field_dict["cell_line"] = cell_line
        if concentration_um is not UNSET:
            field_dict["concentration_um"] = concentration_um
        if dataset is not UNSET:
            field_dict["dataset"] = dataset
        if deployments is not UNSET:
            field_dict["deployments"] = deployments
        if experiments is not UNSET:
            field_dict["experiments"] = experiments
        if model is not UNSET:
            field_dict["model"] = model
        if presets is not UNSET:
            field_dict["presets"] = presets
        if supports_expression_profile is not UNSET:
            field_dict["supports_expression_profile"] = supports_expression_profile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cellgemma_assay import CellgemmaAssay
        from ..models.cellgemma_deployment import CellgemmaDeployment
        from ..models.cellgemma_experiment_option import CellgemmaExperimentOption
        from ..models.cellgemma_preset import CellgemmaPreset

        d = dict(src_dict)
        _assays = d.pop("assays", UNSET)
        assays: list[CellgemmaAssay] | Unset = UNSET
        if _assays is not UNSET:
            assays = []
            for assays_item_data in _assays:
                assays_item = CellgemmaAssay.from_dict(assays_item_data)

                assays.append(assays_item)

        cell_index = d.pop("cell_index", UNSET)

        cell_line = d.pop("cell_line", UNSET)

        concentration_um = d.pop("concentration_um", UNSET)

        dataset = d.pop("dataset", UNSET)

        _deployments = d.pop("deployments", UNSET)
        deployments: list[CellgemmaDeployment] | Unset = UNSET
        if _deployments is not UNSET:
            deployments = []
            for deployments_item_data in _deployments:
                deployments_item = CellgemmaDeployment.from_dict(deployments_item_data)

                deployments.append(deployments_item)

        _experiments = d.pop("experiments", UNSET)
        experiments: list[CellgemmaExperimentOption] | Unset = UNSET
        if _experiments is not UNSET:
            experiments = []
            for experiments_item_data in _experiments:
                experiments_item = CellgemmaExperimentOption.from_dict(experiments_item_data)

                experiments.append(experiments_item)

        model = d.pop("model", UNSET)

        _presets = d.pop("presets", UNSET)
        presets: list[CellgemmaPreset] | Unset = UNSET
        if _presets is not UNSET:
            presets = []
            for presets_item_data in _presets:
                presets_item = CellgemmaPreset.from_dict(presets_item_data)

                presets.append(presets_item)

        supports_expression_profile = d.pop("supports_expression_profile", UNSET)

        cellgemma_catalog = cls(
            assays=assays,
            cell_index=cell_index,
            cell_line=cell_line,
            concentration_um=concentration_um,
            dataset=dataset,
            deployments=deployments,
            experiments=experiments,
            model=model,
            presets=presets,
            supports_expression_profile=supports_expression_profile,
        )

        cellgemma_catalog.additional_properties = d
        return cellgemma_catalog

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
