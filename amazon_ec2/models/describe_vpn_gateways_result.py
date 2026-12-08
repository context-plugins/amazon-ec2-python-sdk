from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_gateway import VpnGateway, VpnGatewayDict


class DescribeVpnGatewaysResult(SdkBaseModel):
    vpn_gateways: Optional[list[VpnGateway]] = Field(default=UNSET, alias="VpnGateways")
    """Information about one or more virtual private gateways."""


class DescribeVpnGatewaysResultDict(TypedDict):
    vpn_gateways: NotRequired[list[VpnGatewayDict]]
