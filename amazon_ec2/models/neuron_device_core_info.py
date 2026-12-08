from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NeuronDeviceCoreInfo(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of cores available to the neuron accelerator."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the neuron accelerator."""


class NeuronDeviceCoreInfoDict(TypedDict):
    count: NotRequired[int]
    version: NotRequired[int]
