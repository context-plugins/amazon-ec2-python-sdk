from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizeClientVpnIngressRequest(SdkBaseModel):
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    target_network_cidr: str = Field(alias="TargetNetworkCidr")
    """The IPv4 address range, in CIDR notation, of the network for which access is being authorized."""

    access_group_id: Optional[str] = Field(default=UNSET, alias="AccessGroupId")
    """The ID of the group to grant access to, for example, the Active Directory group or identity provider (IdP) group.
    Required if AuthorizeAllGroups is false or not specified."""

    authorize_all_groups: Optional[bool] = Field(default=UNSET, alias="AuthorizeAllGroups")
    """Indicates whether to grant access to all clients. Specify true to grant all clients who successfully establish a
    VPN connection access to the network. Must be set to true if AccessGroupId is not specified."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the authorization rule."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class AuthorizeClientVpnIngressRequestDict(TypedDict):
    client_vpn_endpoint_id: str
    target_network_cidr: str
    access_group_id: NotRequired[str]
    authorize_all_groups: NotRequired[bool]
    description: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
