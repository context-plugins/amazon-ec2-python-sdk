from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_connection import VpnConnection, VpnConnectionDict


class ModifyVpnConnectionOptionsResult(SdkBaseModel):
    vpn_connection: Optional[VpnConnection] = Field(default=UNSET, alias="VpnConnection")


class ModifyVpnConnectionOptionsResultDict(TypedDict):
    vpn_connection: NotRequired[VpnConnectionDict]
