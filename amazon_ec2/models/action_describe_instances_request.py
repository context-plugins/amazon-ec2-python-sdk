from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstancesRequest(SdkBaseModel):
    action: Literal["DescribeInstances"] = Field(default="DescribeInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. Default: Describes all your instances."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. affinity - The affinity setting for an instance running on a Dedicated Host (default | host).
    architecture - The instance architecture (i386 | x86_64 | arm64). availability-zone - The Availability Zone of the
    instance. availability-zone-id - The ID of the Availability Zone of the instance. block-device-mapping.attach-time -
    The attach time for an EBS volume mapped to the instance, for example, 2022-09-15T17:15:20.000Z.
    block-device-mapping.delete-on-termination - A Boolean that indicates whether the EBS volume is deleted on instance
    termination. block-device-mapping.device-name -"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You cannot specify this parameter and the
    instance IDs parameter in the same request."""


class ActionDescribeInstancesRequestDict(TypedDict):
    action: Literal["DescribeInstances"]
    version: Literal["2016-11-15"]
    instance_ids: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
