from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .neuron_device_core_info import NeuronDeviceCoreInfo, NeuronDeviceCoreInfoDict
from .neuron_device_memory_info import NeuronDeviceMemoryInfo, NeuronDeviceMemoryInfoDict


class NeuronDeviceInfo(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of neuron accelerators for the instance type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the neuron accelerator."""

    core_info: Optional[NeuronDeviceCoreInfo] = Field(default=UNSET, alias="CoreInfo")
    memory_info: Optional[NeuronDeviceMemoryInfo] = Field(default=UNSET, alias="MemoryInfo")


class NeuronDeviceInfoDict(TypedDict):
    count: NotRequired[int]
    name: NotRequired[str]
    core_info: NotRequired[NeuronDeviceCoreInfoDict]
    memory_info: NotRequired[NeuronDeviceMemoryInfoDict]
