from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceCount(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum number of network interfaces. If this parameter is not specified, there is no minimum limit."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum number of network interfaces. If this parameter is not specified, there is no maximum limit."""


class NetworkInterfaceCountDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
