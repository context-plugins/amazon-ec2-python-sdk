from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect import TransitGatewayConnect, TransitGatewayConnectDict


class DescribeTransitGatewayConnectsResult(SdkBaseModel):
    transit_gateway_connects: Optional[list[TransitGatewayConnect]] = Field(
        default=UNSET, alias="TransitGatewayConnects"
    )
    """Information about the Connect attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayConnectsResultDict(TypedDict):
    transit_gateway_connects: NotRequired[list[TransitGatewayConnectDict]]
    next_token: NotRequired[str]
