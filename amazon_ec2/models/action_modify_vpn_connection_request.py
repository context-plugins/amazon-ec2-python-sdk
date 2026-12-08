from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpnConnectionRequest(SdkBaseModel):
    action: Literal["ModifyVpnConnection"] = Field(default="ModifyVpnConnection", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    customer_gateway_id: Optional[str] = Field(default=UNSET, alias="CustomerGatewayId")
    """The ID of the customer gateway at your end of the VPN connection."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway at the Amazon Web Services side of the VPN connection."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyVpnConnectionRequestDict(TypedDict):
    action: Literal["ModifyVpnConnection"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    transit_gateway_id: NotRequired[str]
    customer_gateway_id: NotRequired[str]
    vpn_gateway_id: NotRequired[str]
    dry_run: NotRequired[bool]
