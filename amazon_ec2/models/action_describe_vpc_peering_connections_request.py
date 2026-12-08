from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcPeeringConnectionsRequest(SdkBaseModel):
    action: Literal["DescribeVpcPeeringConnections"] = Field(default="DescribeVpcPeeringConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_peering_connection_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcPeeringConnectionIds")
    """The IDs of the VPC peering connections. Default: Describes all your VPC peering connections."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. accepter-vpc-info.cidr-block - The IPv4 CIDR block of the accepter VPC. accepter-vpc-info.owner-id -
    The ID of the Amazon Web Services account that owns the accepter VPC. accepter-vpc-info.vpc-id - The ID of the
    accepter VPC. expiration-time - The expiration date and time for the VPC peering connection.
    requester-vpc-info.cidr-block - The IPv4 CIDR block of the requester's VPC. requester-vpc-info.owner-id - The ID of
    the Amazon Web Services account that owns the requester VPC. requester-vpc-info.vpc-id - The ID of the requester
    VPC. status-code - The status of the VPC peering conn"""


class ActionDescribeVpcPeeringConnectionsRequestDict(TypedDict):
    action: Literal["DescribeVpcPeeringConnections"]
    version: Literal["2016-11-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    vpc_peering_connection_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
