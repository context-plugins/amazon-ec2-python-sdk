from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceCountRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum number of network interfaces. To specify no minimum limit, omit this parameter."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum number of network interfaces. To specify no maximum limit, omit this parameter."""


class NetworkInterfaceCountRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
