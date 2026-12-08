from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskImageVolumeDescription(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The volume identifier."""

    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the volume, in GiB."""


class DiskImageVolumeDescriptionDict(TypedDict):
    id: NotRequired[str]
    size: NotRequired[int]
