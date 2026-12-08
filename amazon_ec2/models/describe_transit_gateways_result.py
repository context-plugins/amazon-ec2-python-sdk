from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway import TransitGateway, TransitGatewayDict


class DescribeTransitGatewaysResult(SdkBaseModel):
    transit_gateways: Optional[list[TransitGateway]] = Field(default=UNSET, alias="TransitGateways")
    """Information about the transit gateways."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewaysResultDict(TypedDict):
    transit_gateways: NotRequired[list[TransitGatewayDict]]
    next_token: NotRequired[str]
