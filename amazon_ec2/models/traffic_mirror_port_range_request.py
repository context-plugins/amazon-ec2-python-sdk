from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficMirrorPortRangeRequest(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The first port in the Traffic Mirror port range. This applies to the TCP and UDP protocols."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The last port in the Traffic Mirror port range. This applies to the TCP and UDP protocols."""


class TrafficMirrorPortRangeRequestDict(TypedDict):
    from_port: NotRequired[int]
    to_port: NotRequired[int]
