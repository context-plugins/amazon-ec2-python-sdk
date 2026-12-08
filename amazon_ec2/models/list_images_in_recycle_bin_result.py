from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_recycle_bin_info import ImageRecycleBinInfo, ImageRecycleBinInfoDict


class ListImagesInRecycleBinResult(SdkBaseModel):
    images: Optional[list[ImageRecycleBinInfo]] = Field(default=UNSET, alias="Images")
    """Information about the AMIs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class ListImagesInRecycleBinResultDict(TypedDict):
    images: NotRequired[list[ImageRecycleBinInfoDict]]
    next_token: NotRequired[str]
