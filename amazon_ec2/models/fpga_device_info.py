from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fpga_device_memory_info import FpgaDeviceMemoryInfo, FpgaDeviceMemoryInfoDict


class FpgaDeviceInfo(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the FPGA accelerator."""

    manufacturer: Optional[str] = Field(default=UNSET, alias="Manufacturer")
    """The manufacturer of the FPGA accelerator."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The count of FPGA accelerators for the instance type."""

    memory_info: Optional[FpgaDeviceMemoryInfo] = Field(default=UNSET, alias="MemoryInfo")


class FpgaDeviceInfoDict(TypedDict):
    name: NotRequired[str]
    manufacturer: NotRequired[str]
    count: NotRequired[int]
    memory_info: NotRequired[FpgaDeviceMemoryInfoDict]
