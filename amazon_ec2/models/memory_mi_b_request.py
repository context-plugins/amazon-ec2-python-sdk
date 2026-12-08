from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemoryMiBRequest(SdkBaseModel):
    min: int = Field(alias="Min")
    """The minimum amount of memory, in MiB. To specify no minimum limit, specify 0."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum amount of memory, in MiB. To specify no maximum limit, omit this parameter."""


class MemoryMiBRequestDict(TypedDict):
    min: int
    max: NotRequired[int]
