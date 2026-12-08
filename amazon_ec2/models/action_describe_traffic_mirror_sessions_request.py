from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTrafficMirrorSessionsRequest(SdkBaseModel):
    action: Literal["DescribeTrafficMirrorSessions"] = Field(default="DescribeTrafficMirrorSessions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_session_ids: Optional[list[str]] = Field(default=UNSET, alias="TrafficMirrorSessionIds")
    """The ID of the Traffic Mirror session."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: description: The Traffic Mirror session description.
    network-interface-id: The ID of the Traffic Mirror session network interface. owner-id: The ID of the account that
    owns the Traffic Mirror session. packet-length: The assigned number of packets to mirror. session-number: The
    assigned session number. traffic-mirror-filter-id: The ID of the Traffic Mirror filter. traffic-mirror-session-id:
    The ID of the Traffic Mirror session. traffic-mirror-target-id: The ID of the Traffic Mirror target.
    virtual-network-id: The virtual network ID of the Traffic Mi"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeTrafficMirrorSessionsRequestDict(TypedDict):
    action: Literal["DescribeTrafficMirrorSessions"]
    version: Literal["2016-11-15"]
    traffic_mirror_session_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
