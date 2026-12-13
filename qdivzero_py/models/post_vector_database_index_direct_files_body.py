from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, Unset

T = TypeVar("T", bound="PostVectorDatabaseIndexDirectFilesBody")


@_attrs_define
class PostVectorDatabaseIndexDirectFilesBody:
    """
    Attributes:
        file (File): Original document, up to 50 MiB
        id (str): Document ID
        chunking (str | Unset): JSON chunking configuration
        content (str | Unset): Optional text to index with the file
        content_image_url (str | Unset):
        metadata (str | Unset): JSON object of string metadata
        source (str | Unset): JSON document source
    """

    file: File
    id: str
    chunking: str | Unset = UNSET
    content: str | Unset = UNSET
    content_image_url: str | Unset = UNSET
    metadata: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        id = self.id

        chunking = self.chunking

        content = self.content

        content_image_url = self.content_image_url

        metadata = self.metadata

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
                "id": id,
            }
        )
        if chunking is not UNSET:
            field_dict["chunking"] = chunking
        if content is not UNSET:
            field_dict["content"] = content
        if content_image_url is not UNSET:
            field_dict["content_image_url"] = content_image_url
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))

        files.append(("id", (None, str(self.id).encode(), "text/plain")))

        if not isinstance(self.chunking, Unset):
            files.append(("chunking", (None, str(self.chunking).encode(), "text/plain")))

        if not isinstance(self.content, Unset):
            files.append(("content", (None, str(self.content).encode(), "text/plain")))

        if not isinstance(self.content_image_url, Unset):
            files.append(("content_image_url", (None, str(self.content_image_url).encode(), "text/plain")))

        if not isinstance(self.metadata, Unset):
            files.append(("metadata", (None, str(self.metadata).encode(), "text/plain")))

        if not isinstance(self.source, Unset):
            files.append(("source", (None, str(self.source).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(payload=BytesIO(d.pop("file")))

        id = d.pop("id")

        chunking = d.pop("chunking", UNSET)

        content = d.pop("content", UNSET)

        content_image_url = d.pop("content_image_url", UNSET)

        metadata = d.pop("metadata", UNSET)

        source = d.pop("source", UNSET)

        post_vector_database_index_direct_files_body = cls(
            file=file,
            id=id,
            chunking=chunking,
            content=content,
            content_image_url=content_image_url,
            metadata=metadata,
            source=source,
        )

        post_vector_database_index_direct_files_body.additional_properties = d
        return post_vector_database_index_direct_files_body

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
