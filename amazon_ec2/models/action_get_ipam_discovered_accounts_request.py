from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetIpamDiscoveredAccountsRequest(SdkBaseModel):
    action: Literal["GetIpamDiscoveredAccounts"] = Field(default="GetIpamDiscoveredAccounts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_resource_discovery_id: str = Field(alias="IpamResourceDiscoveryId")
    """A resource discovery ID."""

    discovery_region: str = Field(alias="DiscoveryRegion")
    """The Amazon Web Services Region that the account information is returned from."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Discovered account filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of discovered accounts to return in one page of results."""


class ActionGetIpamDiscoveredAccountsRequestDict(TypedDict):
    action: Literal["GetIpamDiscoveredAccounts"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_resource_discovery_id: str
    discovery_region: str
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
