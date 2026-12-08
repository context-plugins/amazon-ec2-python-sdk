from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_device_memory_info import InferenceDeviceMemoryInfo, InferenceDeviceMemoryInfoDict


class InferenceDeviceInfo(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of Inference accelerators for the instance type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Inference accelerator."""

    manufacturer: Optional[str] = Field(default=UNSET, alias="Manufacturer")
    """The manufacturer of the Inference accelerator."""

    memory_info: Optional[InferenceDeviceMemoryInfo] = Field(default=UNSET, alias="MemoryInfo")


class InferenceDeviceInfoDict(TypedDict):
    count: NotRequired[int]
    name: NotRequired[str]
    manufacturer: NotRequired[str]
    memory_info: NotRequired[InferenceDeviceMemoryInfoDict]
