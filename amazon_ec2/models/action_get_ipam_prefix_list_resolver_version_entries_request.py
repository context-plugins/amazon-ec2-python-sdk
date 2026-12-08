from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetIpamPrefixListResolverVersionEntriesRequest(SdkBaseModel):
    action: Literal["GetIpamPrefixListResolverVersionEntries"] = Field(
        default="GetIpamPrefixListResolverVersionEntries", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_id: str = Field(alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver whose version entries you want to retrieve."""

    ipam_prefix_list_resolver_version: int = Field(alias="IpamPrefixListResolverVersion")
    """The version number of the resolver for which to retrieve CIDR entries. If not specified, the latest version is
    used."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamPrefixListResolverVersionEntriesRequestDict(TypedDict):
    action: Literal["GetIpamPrefixListResolverVersionEntries"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_id: str
    ipam_prefix_list_resolver_version: int
    max_results: NotRequired[int]
    next_token: NotRequired[str]
