from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityAllocationMetadataEntry(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The key of the metadata entry."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the metadata entry."""


class CapacityAllocationMetadataEntryDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
