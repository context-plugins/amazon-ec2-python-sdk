from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_version_entry import (
    IpamPrefixListResolverVersionEntry,
    IpamPrefixListResolverVersionEntryDict,
)


class GetIpamPrefixListResolverVersionEntriesResult(SdkBaseModel):
    entries: Optional[list[IpamPrefixListResolverVersionEntry]] = Field(default=UNSET, alias="Entries")
    """The CIDR entries for the specified resolver version."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamPrefixListResolverVersionEntriesResultDict(TypedDict):
    entries: NotRequired[list[IpamPrefixListResolverVersionEntryDict]]
    next_token: NotRequired[str]
