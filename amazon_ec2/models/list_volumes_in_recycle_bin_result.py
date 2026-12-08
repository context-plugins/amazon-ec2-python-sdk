from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .volume_recycle_bin_info import VolumeRecycleBinInfo, VolumeRecycleBinInfoDict


class ListVolumesInRecycleBinResult(SdkBaseModel):
    volumes: Optional[list[VolumeRecycleBinInfo]] = Field(default=UNSET, alias="Volumes")
    """Information about the volumes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class ListVolumesInRecycleBinResultDict(TypedDict):
    volumes: NotRequired[list[VolumeRecycleBinInfoDict]]
    next_token: NotRequired[str]
