from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PtrUpdateStatus(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value for the PTR record update."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the PTR record update."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason for the PTR record update."""


class PtrUpdateStatusDict(TypedDict):
    value: NotRequired[str]
    status: NotRequired[str]
    reason: NotRequired[str]
