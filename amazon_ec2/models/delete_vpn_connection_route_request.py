from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVpnConnectionRouteRequest(SdkBaseModel):
    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The CIDR block associated with the local subnet of the customer network."""

    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection."""


class DeleteVpnConnectionRouteRequestDict(TypedDict):
    destination_cidr_block: str
    vpn_connection_id: str
