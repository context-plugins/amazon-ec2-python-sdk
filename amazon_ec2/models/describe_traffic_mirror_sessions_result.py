from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_session import TrafficMirrorSession, TrafficMirrorSessionDict


class DescribeTrafficMirrorSessionsResult(SdkBaseModel):
    traffic_mirror_sessions: Optional[list[TrafficMirrorSession]] = Field(default=UNSET, alias="TrafficMirrorSessions")
    """Describes one or more Traffic Mirror sessions. By default, all Traffic Mirror sessions are described.
    Alternatively, you can filter the results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. The value is null when there are no more results to
    return."""


class DescribeTrafficMirrorSessionsResultDict(TypedDict):
    traffic_mirror_sessions: NotRequired[list[TrafficMirrorSessionDict]]
    next_token: NotRequired[str]
