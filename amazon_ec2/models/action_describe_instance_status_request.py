from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceStatusRequest(SdkBaseModel):
    action: Literal["DescribeInstanceStatus"] = Field(default="DescribeInstanceStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. Default: Describes all your instances. Constraints: Maximum 100 explicitly specified instance
    IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You cannot specify this parameter and the
    instance IDs parameter in the same request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone of the instance. availability-zone-id - The ID of the
    Availability Zone of the instance. event.code - The code for the scheduled event (instance-reboot | system-reboot |
    system-maintenance | instance-retirement | instance-stop). event.description - A description of the event.
    event.instance-event-id - The ID of the event whose date and time you are modifying. event.not-after - The latest
    end time for the scheduled event (for example, 2014-09-15T17:15:20.000Z). event.not-before - The earliest start time
    for the scheduled event (for example,"""

    include_all_instances: Optional[bool] = Field(default=UNSET, alias="IncludeAllInstances")
    """When true, includes the health status for all instances. When false, includes the health status for running
    instances only. Default: false"""


class ActionDescribeInstanceStatusRequestDict(TypedDict):
    action: Literal["DescribeInstanceStatus"]
    version: Literal["2016-11-15"]
    instance_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_managed_resources: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    include_all_instances: NotRequired[bool]
