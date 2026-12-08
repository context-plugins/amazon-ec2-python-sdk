from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeIpamPrefixListResolverTargetsRequest(SdkBaseModel):
    action: Literal["DescribeIpamPrefixListResolverTargets"] = Field(
        default="DescribeIpamPrefixListResolverTargets", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    ipam_prefix_list_resolver_target_ids: Optional[list[str]] = Field(
        default=UNSET, alias="IpamPrefixListResolverTargetIds"
    )
    """The IDs of the IPAM prefix list resolver Targets to describe. If not specified, all targets in your account are
    described."""

    ipam_prefix_list_resolver_id: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver to filter targets by. Only targets associated with this resolver will be
    returned."""


class ActionDescribeIpamPrefixListResolverTargetsRequestDict(TypedDict):
    action: Literal["DescribeIpamPrefixListResolverTargets"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    ipam_prefix_list_resolver_target_ids: NotRequired[list[str]]
    ipam_prefix_list_resolver_id: NotRequired[str]
