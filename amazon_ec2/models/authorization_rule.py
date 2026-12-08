from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_authorization_rule_status import ClientVpnAuthorizationRuleStatus, ClientVpnAuthorizationRuleStatusDict


class AuthorizationRule(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint with which the authorization rule is associated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the authorization rule."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the Active Directory group to which the authorization rule grants access."""

    access_all: Optional[bool] = Field(default=UNSET, alias="AccessAll")
    """Indicates whether the authorization rule grants access to all clients."""

    destination_cidr: Optional[str] = Field(default=UNSET, alias="DestinationCidr")
    """The IPv4 address range, in CIDR notation, of the network to which the authorization rule applies."""

    status: Optional[ClientVpnAuthorizationRuleStatus] = Field(default=UNSET, alias="Status")


class AuthorizationRuleDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    description: NotRequired[str]
    group_id: NotRequired[str]
    access_all: NotRequired[bool]
    destination_cidr: NotRequired[str]
    status: NotRequired[ClientVpnAuthorizationRuleStatusDict]
