from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceTopologyRequest(SdkBaseModel):
    action: Literal["DescribeInstanceTopology"] = Field(default="DescribeInstanceTopology", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You can't specify this parameter and the
    instance IDs parameter in the same request. Default: 20"""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. Default: Describes all your instances. Constraints: Maximum 100 explicitly specified instance
    IDs."""

    group_names: Optional[list[str]] = Field(default=UNSET, alias="GroupNames")
    """The name of the placement group that each instance is in. Constraints: Maximum 100 explicitly specified placement
    group names."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The name of the Availability Zone (for example, us-west-2a) or Local Zone (for
    example, us-west-2-lax-1b) that the instance is in. instance-type - The instance type (for example, p4d.24xlarge) or
    instance family (for example, p4d*). You can use the * wildcard to match zero or more characters, or the ? wildcard
    to match zero or one character. zone-id - The ID of the Availability Zone (for example, usw2-az2) or Local Zone (for
    example, usw2-lax1-az1) that the instance is in."""


class ActionDescribeInstanceTopologyRequestDict(TypedDict):
    action: Literal["DescribeInstanceTopology"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    instance_ids: NotRequired[list[str]]
    group_names: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
