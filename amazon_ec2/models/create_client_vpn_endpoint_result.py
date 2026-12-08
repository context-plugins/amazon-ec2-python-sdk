from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_endpoint_status import ClientVpnEndpointStatus, ClientVpnEndpointStatusDict


class CreateClientVpnEndpointResult(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    status: Optional[ClientVpnEndpointStatus] = Field(default=UNSET, alias="Status")
    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name to be used by clients when establishing their VPN session."""


class CreateClientVpnEndpointResultDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    status: NotRequired[ClientVpnEndpointStatusDict]
    dns_name: NotRequired[str]
