from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terminate_connection_status import TerminateConnectionStatus, TerminateConnectionStatusDict


class TerminateClientVpnConnectionsResult(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The user who established the terminated client connections."""

    connection_statuses: Optional[list[TerminateConnectionStatus]] = Field(default=UNSET, alias="ConnectionStatuses")
    """The current state of the client connections."""


class TerminateClientVpnConnectionsResultDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    username: NotRequired[str]
    connection_statuses: NotRequired[list[TerminateConnectionStatusDict]]
