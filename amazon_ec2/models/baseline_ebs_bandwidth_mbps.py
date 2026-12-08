from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BaselineEbsBandwidthMbps(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum baseline bandwidth, in Mbps. If this parameter is not specified, there is no minimum limit."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum baseline bandwidth, in Mbps. If this parameter is not specified, there is no maximum limit."""


class BaselineEbsBandwidthMbpsDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
