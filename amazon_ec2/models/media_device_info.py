from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .media_device_memory_info import MediaDeviceMemoryInfo, MediaDeviceMemoryInfoDict


class MediaDeviceInfo(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of media accelerators for the instance type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the media accelerator."""

    manufacturer: Optional[str] = Field(default=UNSET, alias="Manufacturer")
    """The manufacturer of the media accelerator."""

    memory_info: Optional[MediaDeviceMemoryInfo] = Field(default=UNSET, alias="MemoryInfo")


class MediaDeviceInfoDict(TypedDict):
    count: NotRequired[int]
    name: NotRequired[str]
    manufacturer: NotRequired[str]
    memory_info: NotRequired[MediaDeviceMemoryInfoDict]
