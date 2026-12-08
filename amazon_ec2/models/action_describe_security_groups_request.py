from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSecurityGroupsRequest(SdkBaseModel):
    action: Literal["DescribeSecurityGroups"] = Field(default="DescribeSecurityGroups", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_ids: Optional[list[str]] = Field(default=UNSET, alias="GroupIds")
    """The IDs of the security groups. Required for security groups in a nondefault VPC. Default: Describes all of your
    security groups."""

    group_names: Optional[list[str]] = Field(default=UNSET, alias="GroupNames")
    """[Default VPC] The names of the security groups. You can specify either the security group name or the security
    group ID. Default: Describes all of your security groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. This value can be between 5 and 1000. If this parameter is not specified, then all
    items are returned. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. If using multiple filters for rules, the results include security groups for which any combination
    of rules - not necessarily a single rule - match all filters. description - The description of the security group.
    egress.ip-permission.cidr - An IPv4 CIDR block for an outbound security group rule. egress.ip-permission.from-port -
    For an outbound rule, the start of port range for the TCP and UDP protocols, or an ICMP type number.
    egress.ip-permission.group-id - The ID of a security group that has been referenced in an outbound security group
    rule. egress.ip-permission.group-name - T"""


class ActionDescribeSecurityGroupsRequestDict(TypedDict):
    action: Literal["DescribeSecurityGroups"]
    version: Literal["2016-11-15"]
    group_ids: NotRequired[list[str]]
    group_names: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
