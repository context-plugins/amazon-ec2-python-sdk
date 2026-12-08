from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nat_gateway import NatGateway, NatGatewayDict


class DescribeNatGatewaysResult(SdkBaseModel):
    nat_gateways: Optional[list[NatGateway]] = Field(default=UNSET, alias="NatGateways")
    """Information about the NAT gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeNatGatewaysResultDict(TypedDict):
    nat_gateways: NotRequired[list[NatGatewayDict]]
    next_token: NotRequired[str]
