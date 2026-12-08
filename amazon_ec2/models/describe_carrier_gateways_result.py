from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .carrier_gateway import CarrierGateway, CarrierGatewayDict


class DescribeCarrierGatewaysResult(SdkBaseModel):
    carrier_gateways: Optional[list[CarrierGateway]] = Field(default=UNSET, alias="CarrierGateways")
    """Information about the carrier gateway."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCarrierGatewaysResultDict(TypedDict):
    carrier_gateways: NotRequired[list[CarrierGatewayDict]]
    next_token: NotRequired[str]
