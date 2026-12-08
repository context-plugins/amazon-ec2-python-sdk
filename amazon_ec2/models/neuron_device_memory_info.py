from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NeuronDeviceMemoryInfo(SdkBaseModel):
    size_in_mi_b: Optional[int] = Field(default=UNSET, alias="SizeInMiB")
    """The size of the memory available to the neuron accelerator, in MiB."""


class NeuronDeviceMemoryInfoDict(TypedDict):
    size_in_mi_b: NotRequired[int]
