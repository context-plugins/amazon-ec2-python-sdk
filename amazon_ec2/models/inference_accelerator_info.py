from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inference_device_info import InferenceDeviceInfo, InferenceDeviceInfoDict


class InferenceAcceleratorInfo(SdkBaseModel):
    accelerators: Optional[list[InferenceDeviceInfo]] = Field(default=UNSET, alias="Accelerators")
    """Describes the Inference accelerators for the instance type."""

    total_inference_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="TotalInferenceMemoryInMiB")
    """The total size of the memory for the inference accelerators for the instance type, in MiB."""


class InferenceAcceleratorInfoDict(TypedDict):
    accelerators: NotRequired[list[InferenceDeviceInfoDict]]
    total_inference_memory_in_mi_b: NotRequired[int]
