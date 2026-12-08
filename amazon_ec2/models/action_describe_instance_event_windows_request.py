from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceEventWindowsRequest(SdkBaseModel):
    action: Literal["DescribeInstanceEventWindows"] = Field(default="DescribeInstanceEventWindows", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_event_window_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceEventWindowIds")
    """The IDs of the event windows."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. dedicated-host-id - The event windows associated with the specified Dedicated Host ID.
    event-window-name - The event windows associated with the specified names. instance-id - The event windows
    associated with the specified instance ID. instance-tag - The event windows associated with the specified tag and
    value. instance-tag-key - The event windows associated with the specified tag key, regardless of the value.
    instance-tag-value - The event windows associated with the specified tag value, regardless of the key. tag: - The
    key/value combination of a tag assigned to the ev"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value. This value can be between 20 and 500. You cannot specify this parameter and the
    event window IDs parameter in the same call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ActionDescribeInstanceEventWindowsRequestDict(TypedDict):
    action: Literal["DescribeInstanceEventWindows"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_event_window_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
