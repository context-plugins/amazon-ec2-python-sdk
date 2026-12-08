from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryMiB(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum amount of memory, in MiB. If this parameter is not specified, there is no minimum limit."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum amount of memory, in MiB. If this parameter is not specified, there is no maximum limit."""


class MemoryMiBDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
