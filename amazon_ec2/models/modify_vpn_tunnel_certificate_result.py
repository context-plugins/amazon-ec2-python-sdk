from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_connection import VpnConnection, VpnConnectionDict


class ModifyVpnTunnelCertificateResult(SdkBaseModel):
    vpn_connection: Optional[VpnConnection] = Field(default=UNSET, alias="VpnConnection")


class ModifyVpnTunnelCertificateResultDict(TypedDict):
    vpn_connection: NotRequired[VpnConnectionDict]
