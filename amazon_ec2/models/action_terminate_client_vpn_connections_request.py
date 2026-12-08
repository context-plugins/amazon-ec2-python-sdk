from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTerminateClientVpnConnectionsRequest(SdkBaseModel):
    action: Literal["TerminateClientVpnConnections"] = Field(default="TerminateClientVpnConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint to which the client is connected."""

    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The ID of the client connection to be terminated."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The name of the user who initiated the connection. Use this option to terminate all active connections for the
    specified user. This option can only be used if the user has established up to five connections."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionTerminateClientVpnConnectionsRequestDict(TypedDict):
    action: Literal["TerminateClientVpnConnections"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    connection_id: NotRequired[str]
    username: NotRequired[str]
    dry_run: NotRequired[bool]
