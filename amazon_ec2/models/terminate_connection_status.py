from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_connection_status import ClientVpnConnectionStatus, ClientVpnConnectionStatusDict


class TerminateConnectionStatus(SdkBaseModel):
    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The ID of the client connection."""

    previous_status: Optional[ClientVpnConnectionStatus] = Field(default=UNSET, alias="PreviousStatus")
    current_status: Optional[ClientVpnConnectionStatus] = Field(default=UNSET, alias="CurrentStatus")


class TerminateConnectionStatusDict(TypedDict):
    connection_id: NotRequired[str]
    previous_status: NotRequired[ClientVpnConnectionStatusDict]
    current_status: NotRequired[ClientVpnConnectionStatusDict]
