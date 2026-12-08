from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetIpamPrefixListResolverVersionsRequest(SdkBaseModel):
    action: Literal["GetIpamPrefixListResolverVersions"] = Field(
        default="GetIpamPrefixListResolverVersions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_id: str = Field(alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver whose versions you want to retrieve."""

    ipam_prefix_list_resolver_versions: Optional[list[int]] = Field(
        default=UNSET, alias="IpamPrefixListResolverVersions"
    )
    """Specific version numbers to retrieve. If not specified, all versions are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to limit the results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamPrefixListResolverVersionsRequestDict(TypedDict):
    action: Literal["GetIpamPrefixListResolverVersions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_id: str
    ipam_prefix_list_resolver_versions: NotRequired[list[int]]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
