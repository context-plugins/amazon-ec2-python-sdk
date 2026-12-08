from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_client_vpn_endpoint_status import CodeClientVpnEndpointStatusOrStr


class ClientVpnEndpointStatus(SdkBaseModel):
    code: Optional[CodeClientVpnEndpointStatusOrStr] = Field(default=UNSET, alias="Code")
    """The state of the Client VPN endpoint. Possible states include: pending-associate - The Client VPN endpoint has
    been created but no target networks have been associated. The Client VPN endpoint cannot accept connections.
    available - The Client VPN endpoint has been created and a target network has been associated. The Client VPN
    endpoint can accept connections. deleting - The Client VPN endpoint is being deleted. The Client VPN endpoint cannot
    accept connections. deleted - The Client VPN endpoint has been deleted. The Client VPN endpoint cannot accept
    connections. pending - The Client VPN endpo"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the Client VPN endpoint."""


class ClientVpnEndpointStatusDict(TypedDict):
    code: NotRequired[CodeClientVpnEndpointStatusOrStr]
    message: NotRequired[str]
