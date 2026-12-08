from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_gateway import VpnGateway, VpnGatewayDict


class CreateVpnGatewayResult(SdkBaseModel):
    vpn_gateway: Optional[VpnGateway] = Field(default=UNSET, alias="VpnGateway")


class CreateVpnGatewayResultDict(TypedDict):
    vpn_gateway: NotRequired[VpnGatewayDict]
