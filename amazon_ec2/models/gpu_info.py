from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gpu_device_info import GpuDeviceInfo, GpuDeviceInfoDict


class GpuInfo(SdkBaseModel):
    gpus: Optional[list[GpuDeviceInfo]] = Field(default=UNSET, alias="Gpus")
    """Describes the GPU accelerators for the instance type."""

    total_gpu_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="TotalGpuMemoryInMiB")
    """The total size of the memory for the GPU accelerators for the instance type, in MiB."""


class GpuInfoDict(TypedDict):
    gpus: NotRequired[list[GpuDeviceInfoDict]]
    total_gpu_memory_in_mi_b: NotRequired[int]
