from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fpga_device_info import FpgaDeviceInfo, FpgaDeviceInfoDict


class FpgaInfo(SdkBaseModel):
    fpgas: Optional[list[FpgaDeviceInfo]] = Field(default=UNSET, alias="Fpgas")
    """Describes the FPGAs for the instance type."""

    total_fpga_memory_in_mi_b: Optional[int] = Field(default=UNSET, alias="TotalFpgaMemoryInMiB")
    """The total memory of all FPGA accelerators for the instance type."""


class FpgaInfoDict(TypedDict):
    fpgas: NotRequired[list[FpgaDeviceInfoDict]]
    total_fpga_memory_in_mi_b: NotRequired[int]
