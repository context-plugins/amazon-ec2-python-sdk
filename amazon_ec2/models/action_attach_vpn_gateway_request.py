from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAttachVpnGatewayRequest(SdkBaseModel):
    action: Literal["AttachVpnGateway"] = Field(default="AttachVpnGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    vpn_gateway_id: str = Field(alias="VpnGatewayId")
    """The ID of the virtual private gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAttachVpnGatewayRequestDict(TypedDict):
    action: Literal["AttachVpnGateway"]
    version: Literal["2016-11-15"]
    vpc_id: str
    vpn_gateway_id: str
    dry_run: NotRequired[bool]
