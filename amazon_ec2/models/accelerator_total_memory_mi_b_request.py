from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AcceleratorTotalMemoryMiBRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum amount of accelerator memory, in MiB. To specify no minimum limit, omit this parameter."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum amount of accelerator memory, in MiB. To specify no maximum limit, omit this parameter."""


class AcceleratorTotalMemoryMiBRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
