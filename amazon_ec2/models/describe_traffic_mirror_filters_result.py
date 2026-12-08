from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter import TrafficMirrorFilter, TrafficMirrorFilterDict


class DescribeTrafficMirrorFiltersResult(SdkBaseModel):
    traffic_mirror_filters: Optional[list[TrafficMirrorFilter]] = Field(default=UNSET, alias="TrafficMirrorFilters")
    """Information about one or more Traffic Mirror filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. The value is null when there are no more results to
    return."""


class DescribeTrafficMirrorFiltersResultDict(TypedDict):
    traffic_mirror_filters: NotRequired[list[TrafficMirrorFilterDict]]
    next_token: NotRequired[str]
