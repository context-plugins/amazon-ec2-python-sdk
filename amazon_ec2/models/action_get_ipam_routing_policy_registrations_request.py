from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetIpamRoutingPolicyRegistrationsRequest(SdkBaseModel):
    action: Literal["GetIpamRoutingPolicyRegistrations"] = Field(
        default="GetIpamRoutingPolicyRegistrations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """Filter results to a specific CIDR prefix."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. If not specified, all available results are returned.
    To retrieve the remaining results, make another call with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamRoutingPolicyRegistrationsRequestDict(TypedDict):
    action: Literal["GetIpamRoutingPolicyRegistrations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_id: str
    cidr: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
