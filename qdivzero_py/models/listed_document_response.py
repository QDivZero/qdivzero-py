from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.listed_document_response_metadata import ListedDocumentResponseMetadata
    from ..models.search_hit_source_response import SearchHitSourceResponse


T = TypeVar("T", bound="ListedDocumentResponse")


@_attrs_define
class ListedDocumentResponse:
    """
    Attributes:
        chunk_index (int | Unset):
        content (str | Unset):
        id (str | Unset):
        metadata (ListedDocumentResponseMetadata | Unset):
        parent_document_id (str | Unset):
        source (SearchHitSourceResponse | Unset):
        updated_at (str | Unset):
    """

    chunk_index: int | Unset = UNSET
    content: str | Unset = UNSET
    id: str | Unset = UNSET
    metadata: ListedDocumentResponseMetadata | Unset = UNSET
    parent_document_id: str | Unset = UNSET
    source: SearchHitSourceResponse | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chunk_index = self.chunk_index

        content = self.content

        id = self.id

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        parent_document_id = self.parent_document_id

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chunk_index is not UNSET:
            field_dict["chunk_index"] = chunk_index
        if content is not UNSET:
            field_dict["content"] = content
        if id is not UNSET:
            field_dict["id"] = id
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if parent_document_id is not UNSET:
            field_dict["parent_document_id"] = parent_document_id
        if source is not UNSET:
            field_dict["source"] = source
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listed_document_response_metadata import ListedDocumentResponseMetadata
        from ..models.search_hit_source_response import SearchHitSourceResponse

        d = dict(src_dict)
        chunk_index = d.pop("chunk_index", UNSET)

        content = d.pop("content", UNSET)

        id = d.pop("id", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: ListedDocumentResponseMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = ListedDocumentResponseMetadata.from_dict(_metadata)

        parent_document_id = d.pop("parent_document_id", UNSET)

        _source = d.pop("source", UNSET)
        source: SearchHitSourceResponse | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = SearchHitSourceResponse.from_dict(_source)

        updated_at = d.pop("updated_at", UNSET)

        listed_document_response = cls(
            chunk_index=chunk_index,
            content=content,
            id=id,
            metadata=metadata,
            parent_document_id=parent_document_id,
            source=source,
            updated_at=updated_at,
        )

        listed_document_response.additional_properties = d
        return listed_document_response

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
