from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteVpnGatewayRequest(SdkBaseModel):
    action: Literal["DeleteVpnGateway"] = Field(default="DeleteVpnGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_gateway_id: str = Field(alias="VpnGatewayId")
    """The ID of the virtual private gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteVpnGatewayRequestDict(TypedDict):
    action: Literal["DeleteVpnGateway"]
    version: Literal["2016-11-15"]
    vpn_gateway_id: str
    dry_run: NotRequired[bool]
