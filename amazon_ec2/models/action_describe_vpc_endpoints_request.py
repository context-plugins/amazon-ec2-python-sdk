from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpoints"] = Field(default="DescribeVpcEndpoints", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcEndpointIds")
    """The IDs of the VPC endpoints."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. ip-address-type - The IP address type (ipv4 | ipv6). service-name - The name of the service.
    service-region - The Region of the service. tag: - The key/value combination of a tag assigned to the resource. Use
    the tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a
    tag with the key Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value.
    tag-key - The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a
    specific key, regardless of the ta"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. The request returns a token that you can specify in a
    subsequent call to get the next set of results. Constraint: If the value is greater than 1,000, we return only 1,000
    items."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a prior call.)"""


class ActionDescribeVpcEndpointsRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpoints"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_endpoint_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
