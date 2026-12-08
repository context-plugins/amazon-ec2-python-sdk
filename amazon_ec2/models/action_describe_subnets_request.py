from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSubnetsRequest(SdkBaseModel):
    action: Literal["DescribeSubnets"] = Field(default="DescribeSubnets", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone for the subnet. You can also use availabilityZone as the
    filter name. availability-zone-id - The ID of the Availability Zone for the subnet. You can also use
    availabilityZoneId as the filter name. available-ip-address-count - The number of IPv4 addresses in the subnet that
    are available. cidr-block - The IPv4 CIDR block of the subnet. The CIDR block you specify must exactly match the
    subnet's CIDR block for information to be returned for the subnet. You can also use cidr or cidrBlock as the filter
    names. customer-owned-ipv4-pool - The cust"""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="SubnetIds")
    """The IDs of the subnets. Default: Describes all your subnets."""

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


class ActionDescribeSubnetsRequestDict(TypedDict):
    action: Literal["DescribeSubnets"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    subnet_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
