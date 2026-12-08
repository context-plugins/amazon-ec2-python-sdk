from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver import IpamPrefixListResolver, IpamPrefixListResolverDict


class DescribeIpamPrefixListResolversResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_prefix_list_resolvers: Optional[list[IpamPrefixListResolver]] = Field(
        default=UNSET, alias="IpamPrefixListResolvers"
    )
    """Information about the IPAM prefix list resolvers."""


class DescribeIpamPrefixListResolversResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_prefix_list_resolvers: NotRequired[list[IpamPrefixListResolverDict]]
