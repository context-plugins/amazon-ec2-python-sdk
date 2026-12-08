from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PortRange(SdkBaseModel):
    from_: Optional[int] = Field(default=UNSET, alias="From")
    """The first port in the range."""

    to: Optional[int] = Field(default=UNSET, alias="To")
    """The last port in the range."""


class PortRangeDict(TypedDict):
    from_: NotRequired[int]
    to: NotRequired[int]
