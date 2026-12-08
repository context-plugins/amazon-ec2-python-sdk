from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionCreateVpnConnectionRouteRequest(SdkBaseModel):
    action: Literal["CreateVpnConnectionRoute"] = Field(default="CreateVpnConnectionRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The CIDR block associated with the local subnet of the customer network."""

    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection."""


class ActionCreateVpnConnectionRouteRequestDict(TypedDict):
    action: Literal["CreateVpnConnectionRoute"]
    version: Literal["2016-11-15"]
    destination_cidr_block: str
    vpn_connection_id: str
