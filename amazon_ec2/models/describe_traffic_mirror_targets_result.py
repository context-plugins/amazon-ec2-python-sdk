from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_target import TrafficMirrorTarget, TrafficMirrorTargetDict


class DescribeTrafficMirrorTargetsResult(SdkBaseModel):
    traffic_mirror_targets: Optional[list[TrafficMirrorTarget]] = Field(default=UNSET, alias="TrafficMirrorTargets")
    """Information about one or more Traffic Mirror targets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. The value is null when there are no more results to
    return."""


class DescribeTrafficMirrorTargetsResultDict(TypedDict):
    traffic_mirror_targets: NotRequired[list[TrafficMirrorTargetDict]]
    next_token: NotRequired[str]
