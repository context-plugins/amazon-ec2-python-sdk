from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gpu_device_memory_info import GpuDeviceMemoryInfo, GpuDeviceMemoryInfoDict


class GpuDeviceInfo(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the GPU accelerator."""

    manufacturer: Optional[str] = Field(default=UNSET, alias="Manufacturer")
    """The manufacturer of the GPU accelerator."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of GPUs for the instance type."""

    logical_gpu_count: Optional[int] = Field(default=UNSET, alias="LogicalGpuCount")
    """Total number of GPU devices of this type."""

    gpu_partition_size: Optional[float] = Field(default=UNSET, alias="GpuPartitionSize")
    """The size of each GPU as a fraction of a full GPU, between 0 (excluded) and 1 (included)."""

    workloads: Optional[list[str]] = Field(default=UNSET, alias="Workloads")
    """A list of workload types this GPU supports."""

    memory_info: Optional[GpuDeviceMemoryInfo] = Field(default=UNSET, alias="MemoryInfo")


class GpuDeviceInfoDict(TypedDict):
    name: NotRequired[str]
    manufacturer: NotRequired[str]
    count: NotRequired[int]
    logical_gpu_count: NotRequired[int]
    gpu_partition_size: NotRequired[float]
    workloads: NotRequired[list[str]]
    memory_info: NotRequired[GpuDeviceMemoryInfoDict]
