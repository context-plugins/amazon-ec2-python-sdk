from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .neuron_device_info import NeuronDeviceInfo, NeuronDeviceInfoDict


class NeuronInfo(SdkBaseModel):
    neuron_devices: Optional[list[NeuronDeviceInfo]] = Field(default=UNSET, alias="NeuronDevices")
    """Describes the neuron accelerators for the instance type."""

    total_neuron_device_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="TotalNeuronDeviceMemoryInMiB")
    """The total size of the memory for the neuron accelerators for the instance type, in MiB."""


class NeuronInfoDict(TypedDict):
    neuron_devices: NotRequired[list[NeuronDeviceInfoDict]]
    total_neuron_device_memory_in_mi_b: NotRequired[int]
