from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTrafficMirrorFiltersRequest(SdkBaseModel):
    action: Literal["DescribeTrafficMirrorFilters"] = Field(default="DescribeTrafficMirrorFilters", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_ids: Optional[list[str]] = Field(default=UNSET, alias="TrafficMirrorFilterIds")
    """The ID of the Traffic Mirror filter."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: description: The Traffic Mirror filter description.
    traffic-mirror-filter-id: The ID of the Traffic Mirror filter."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeTrafficMirrorFiltersRequestDict(TypedDict):
    action: Literal["DescribeTrafficMirrorFilters"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
