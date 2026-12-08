from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryGiBPerVCpu(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The minimum amount of memory per vCPU, in GiB. If this parameter is not specified, there is no minimum limit."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The maximum amount of memory per vCPU, in GiB. If this parameter is not specified, there is no maximum limit."""


class MemoryGiBPerVCpuDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
