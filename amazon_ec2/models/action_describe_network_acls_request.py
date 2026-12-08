from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkAclsRequest(SdkBaseModel):
    action: Literal["DescribeNetworkAcls"] = Field(default="DescribeNetworkAcls", alias="Action")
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

    network_acl_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkAclIds")
    """The IDs of the network ACLs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. association.association-id - The ID of an association ID for the ACL. association.network-acl-id -
    The ID of the network ACL involved in the association. association.subnet-id - The ID of the subnet involved in the
    association. default - Indicates whether the ACL is the default network ACL for the VPC. entry.cidr - The IPv4 CIDR
    range specified in the entry. entry.icmp.code - The ICMP code specified in the entry, if any. entry.icmp.type - The
    ICMP type specified in the entry, if any. entry.ipv6-cidr - The IPv6 CIDR range specified in the entry.
    entry.port-range.from - The start of"""


class ActionDescribeNetworkAclsRequestDict(TypedDict):
    action: Literal["DescribeNetworkAcls"]
    version: Literal["2016-11-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    network_acl_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
