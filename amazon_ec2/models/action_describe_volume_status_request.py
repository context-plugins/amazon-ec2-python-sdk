from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVolumeStatusRequest(SdkBaseModel):
    action: Literal["DescribeVolumeStatus"] = Field(default="DescribeVolumeStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    volume_ids: Optional[list[str]] = Field(default=UNSET, alias="VolumeIds")
    """The IDs of the volumes. Default: Describes all your volumes."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. action.code - The action code for the event (for example, enable-volume-io). action.description - A
    description of the action. action.event-id - The event ID associated with the action. availability-zone - The
    Availability Zone of the instance. event.description - A description of the event. event.event-id - The event ID.
    event.event-type - The event type (for io-enabled: passed | failed; for io-performance: io-performance:degraded |
    io-performance:severely-degraded | io-performance:stalled). event.not-after - The latest end time for the event.
    event.not-before - The earliest star"""


class ActionDescribeVolumeStatusRequestDict(TypedDict):
    action: Literal["DescribeVolumeStatus"]
    version: Literal["2016-11-15"]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    volume_ids: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
