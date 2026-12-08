from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_ancestry_entry import ImageAncestryEntry, ImageAncestryEntryDict


class GetImageAncestryResult(SdkBaseModel):
    image_ancestry_entries: Optional[list[ImageAncestryEntry]] = Field(default=UNSET, alias="ImageAncestryEntries")
    """A list of entries in the AMI ancestry chain, from the specified AMI to the root AMI."""


class GetImageAncestryResultDict(TypedDict):
    image_ancestry_entries: NotRequired[list[ImageAncestryEntryDict]]
