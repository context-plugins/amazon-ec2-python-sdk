from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InferenceDeviceMemoryInfo(SdkBaseModel):
    size_in_mi_b: Optional[int] = Field(default=UNSET, alias="SizeInMiB")
    """The size of the memory available to the inference accelerator, in MiB."""


class InferenceDeviceMemoryInfoDict(TypedDict):
    size_in_mi_b: NotRequired[int]
