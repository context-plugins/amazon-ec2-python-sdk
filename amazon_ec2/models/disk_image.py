from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_image_detail import DiskImageDetail, DiskImageDetailDict
from .volume_detail import VolumeDetail, VolumeDetailDict


class DiskImage(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the disk image."""

    image: Optional[DiskImageDetail] = Field(default=UNSET, alias="Image")
    volume: Optional[VolumeDetail] = Field(default=UNSET, alias="Volume")


class DiskImageDict(TypedDict):
    description: NotRequired[str]
    image: NotRequired[DiskImageDetailDict]
    volume: NotRequired[VolumeDetailDict]
