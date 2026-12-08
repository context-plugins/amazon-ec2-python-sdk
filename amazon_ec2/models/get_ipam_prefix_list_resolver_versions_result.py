from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_version import IpamPrefixListResolverVersion, IpamPrefixListResolverVersionDict


class GetIpamPrefixListResolverVersionsResult(SdkBaseModel):
    ipam_prefix_list_resolver_versions: Optional[list[IpamPrefixListResolverVersion]] = Field(
        default=UNSET, alias="IpamPrefixListResolverVersions"
    )
    """Information about the IPAM prefix list resolver versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamPrefixListResolverVersionsResultDict(TypedDict):
    ipam_prefix_list_resolver_versions: NotRequired[list[IpamPrefixListResolverVersionDict]]
    next_token: NotRequired[str]
