from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficMirrorPortRange(SdkBaseModel):
    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The start of the Traffic Mirror port range. This applies to the TCP and UDP protocols."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The end of the Traffic Mirror port range. This applies to the TCP and UDP protocols."""


class TrafficMirrorPortRangeDict(TypedDict):
    from_port: NotRequired[int]
    to_port: NotRequired[int]
