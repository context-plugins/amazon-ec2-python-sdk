from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTrafficMirrorTargetsRequest(SdkBaseModel):
    action: Literal["DescribeTrafficMirrorTargets"] = Field(default="DescribeTrafficMirrorTargets", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_target_ids: Optional[list[str]] = Field(default=UNSET, alias="TrafficMirrorTargetIds")
    """The ID of the Traffic Mirror targets."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: description: The Traffic Mirror target description.
    network-interface-id: The ID of the Traffic Mirror session network interface. network-load-balancer-arn: The Amazon
    Resource Name (ARN) of the Network Load Balancer that is associated with the session. owner-id: The ID of the
    account that owns the Traffic Mirror session. traffic-mirror-target-id: The ID of the Traffic Mirror target."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeTrafficMirrorTargetsRequestDict(TypedDict):
    action: Literal["DescribeTrafficMirrorTargets"]
    version: Literal["2016-11-15"]
    traffic_mirror_target_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
