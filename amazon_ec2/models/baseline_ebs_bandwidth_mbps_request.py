from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BaselineEbsBandwidthMbpsRequest(SdkBaseModel):
    min: Optional[int] = Field(default=UNSET, alias="Min")
    """The minimum baseline bandwidth, in Mbps. To specify no minimum limit, omit this parameter."""

    max: Optional[int] = Field(default=UNSET, alias="Max")
    """The maximum baseline bandwidth, in Mbps. To specify no maximum limit, omit this parameter."""


class BaselineEbsBandwidthMbpsRequestDict(TypedDict):
    min: NotRequired[int]
    max: NotRequired[int]
