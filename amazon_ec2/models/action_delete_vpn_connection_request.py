from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteVpnConnectionRequest(SdkBaseModel):
    action: Literal["DeleteVpnConnection"] = Field(default="DeleteVpnConnection", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteVpnConnectionRequestDict(TypedDict):
    action: Literal["DeleteVpnConnection"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    dry_run: NotRequired[bool]
