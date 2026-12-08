from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_discovered_account import IpamDiscoveredAccount, IpamDiscoveredAccountDict


class GetIpamDiscoveredAccountsResult(SdkBaseModel):
    ipam_discovered_accounts: Optional[list[IpamDiscoveredAccount]] = Field(
        default=UNSET, alias="IpamDiscoveredAccounts"
    )
    """Discovered accounts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class GetIpamDiscoveredAccountsResultDict(TypedDict):
    ipam_discovered_accounts: NotRequired[list[IpamDiscoveredAccountDict]]
    next_token: NotRequired[str]
