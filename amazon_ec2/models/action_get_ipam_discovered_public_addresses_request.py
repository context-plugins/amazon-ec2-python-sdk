from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetIpamDiscoveredPublicAddressesRequest(SdkBaseModel):
    action: Literal["GetIpamDiscoveredPublicAddresses"] = Field(
        default="GetIpamDiscoveredPublicAddresses", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_resource_discovery_id: str = Field(alias="IpamResourceDiscoveryId")
    """An IPAM resource discovery ID."""

    address_region: str = Field(alias="AddressRegion")
    """The Amazon Web Services Region for the IP address."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of IPAM discovered public addresses to return in one page of results."""


class ActionGetIpamDiscoveredPublicAddressesRequestDict(TypedDict):
    action: Literal["GetIpamDiscoveredPublicAddresses"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_resource_discovery_id: str
    address_region: str
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
