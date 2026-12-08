from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRevokeClientVpnIngressRequest(SdkBaseModel):
    action: Literal["RevokeClientVpnIngress"] = Field(default="RevokeClientVpnIngress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint with which the authorization rule is associated."""

    target_network_cidr: str = Field(alias="TargetNetworkCidr")
    """The IPv4 address range, in CIDR notation, of the network for which access is being removed."""

    access_group_id: Optional[str] = Field(default=UNSET, alias="AccessGroupId")
    """The ID of the Active Directory group for which to revoke access."""

    revoke_all_groups: Optional[bool] = Field(default=UNSET, alias="RevokeAllGroups")
    """Indicates whether access should be revoked for all groups for a single TargetNetworkCidr that earlier authorized
    ingress for all groups using AuthorizeAllGroups. This does not impact other authorization rules that allowed ingress
    to the same TargetNetworkCidr with a specific AccessGroupId."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionRevokeClientVpnIngressRequestDict(TypedDict):
    action: Literal["RevokeClientVpnIngress"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    target_network_cidr: str
    access_group_id: NotRequired[str]
    revoke_all_groups: NotRequired[bool]
    dry_run: NotRequired[bool]
