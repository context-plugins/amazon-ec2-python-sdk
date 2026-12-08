from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcsRequest(SdkBaseModel):
    action: Literal["DescribeVpcs"] = Field(default="DescribeVpcs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. cidr - The primary IPv4 CIDR block of the VPC. The CIDR block you specify must exactly match the
    VPC's CIDR block for information to be returned for the VPC. Must contain the slash followed by one or two digits
    (for example, /28). cidr-block-association.cidr-block - An IPv4 CIDR block associated with the VPC.
    cidr-block-association.association-id - The association ID for an IPv4 CIDR block associated with the VPC.
    cidr-block-association.state - The state of an IPv4 CIDR block associated with the VPC. dhcp-options-id - The ID of
    a set of DHCP options. ipv6-cidr-block-association.ip"""

    vpc_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcIds")
    """The IDs of the VPCs."""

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


class ActionDescribeVpcsRequestDict(TypedDict):
    action: Literal["DescribeVpcs"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    vpc_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
