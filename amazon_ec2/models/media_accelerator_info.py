from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_device_info import MediaDeviceInfo, MediaDeviceInfoDict


class MediaAcceleratorInfo(SdkBaseModel):
    accelerators: Optional[list[MediaDeviceInfo]] = Field(default=UNSET, alias="Accelerators")
    """Describes the media accelerators for the instance type."""

    total_media_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="TotalMediaMemoryInMiB")
    """The total size of the memory for the media accelerators for the instance type, in MiB."""


class MediaAcceleratorInfoDict(TypedDict):
    accelerators: NotRequired[list[MediaDeviceInfoDict]]
    total_media_memory_in_mi_b: NotRequired[int]
