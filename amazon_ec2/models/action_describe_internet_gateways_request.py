from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInternetGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeInternetGateways"] = Field(default="DescribeInternetGateways", alias="Action")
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

    internet_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="InternetGatewayIds")
    """The IDs of the internet gateways. Default: Describes all your internet gateways."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. attachment.state - The current state of the attachment between the gateway and the VPC (available).
    Present only if a VPC is attached. attachment.vpc-id - The ID of an attached VPC. internet-gateway-id - The ID of
    the Internet gateway. owner-id - The ID of the Amazon Web Services account that owns the internet gateway. tag - The
    key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the
    filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA, specify
    tag:Owner for the filter n"""


class ActionDescribeInternetGatewaysRequestDict(TypedDict):
    action: Literal["DescribeInternetGateways"]
    version: Literal["2016-11-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    internet_gateway_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
