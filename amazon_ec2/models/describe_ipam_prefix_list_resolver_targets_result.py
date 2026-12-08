from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_target import IpamPrefixListResolverTarget, IpamPrefixListResolverTargetDict


class DescribeIpamPrefixListResolverTargetsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_prefix_list_resolver_targets: Optional[list[IpamPrefixListResolverTarget]] = Field(
        default=UNSET, alias="IpamPrefixListResolverTargets"
    )
    """Information about the IPAM prefix list resolver Targets."""


class DescribeIpamPrefixListResolverTargetsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_prefix_list_resolver_targets: NotRequired[list[IpamPrefixListResolverTargetDict]]
