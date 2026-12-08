from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FpgaDeviceMemoryInfo(SdkBaseModel):
    size_in_mi_b: Optional[int] = Field(default=UNSET, alias="SizeInMiB")
    """The size of the memory available to the FPGA accelerator, in MiB."""


class FpgaDeviceMemoryInfoDict(TypedDict):
    size_in_mi_b: NotRequired[int]
