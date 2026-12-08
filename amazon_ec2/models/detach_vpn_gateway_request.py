from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachVpnGatewayRequest(SdkBaseModel):
    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    vpn_gateway_id: str = Field(alias="VpnGatewayId")
    """The ID of the virtual private gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DetachVpnGatewayRequestDict(TypedDict):
    vpc_id: str
    vpn_gateway_id: str
    dry_run: NotRequired[bool]
