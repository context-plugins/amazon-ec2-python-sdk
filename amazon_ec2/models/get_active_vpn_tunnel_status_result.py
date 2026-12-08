from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_vpn_tunnel_status import ActiveVpnTunnelStatus, ActiveVpnTunnelStatusDict


class GetActiveVpnTunnelStatusResult(SdkBaseModel):
    active_vpn_tunnel_status: Optional[ActiveVpnTunnelStatus] = Field(default=UNSET, alias="ActiveVpnTunnelStatus")


class GetActiveVpnTunnelStatusResultDict(TypedDict):
    active_vpn_tunnel_status: NotRequired[ActiveVpnTunnelStatusDict]
