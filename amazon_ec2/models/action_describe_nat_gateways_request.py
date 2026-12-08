from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNatGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeNatGateways"] = Field(default="DescribeNatGateways", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filter: Optional[list[Filter]] = Field(default=UNSET, alias="Filter")
    """The filters. nat-gateway-id - The ID of the NAT gateway. state - The state of the NAT gateway (pending | failed |
    available | deleting | deleted). subnet-id - The ID of the subnet in which the NAT gateway resides. tag - The
    key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the
    filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA, specify
    tag:Owner for the filter name and TeamA for the filter value. tag-key - The key of a tag assigned to the resource.
    Use this filter to find all res"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    nat_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="NatGatewayIds")
    """The IDs of the NAT gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionDescribeNatGatewaysRequestDict(TypedDict):
    action: Literal["DescribeNatGateways"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filter: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    nat_gateway_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
