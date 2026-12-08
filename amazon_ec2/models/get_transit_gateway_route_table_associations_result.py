from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_association import (
    TransitGatewayRouteTableAssociation,
    TransitGatewayRouteTableAssociationDict,
)


class GetTransitGatewayRouteTableAssociationsResult(SdkBaseModel):
    associations: Optional[list[TransitGatewayRouteTableAssociation]] = Field(default=UNSET, alias="Associations")
    """Information about the associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayRouteTableAssociationsResultDict(TypedDict):
    associations: NotRequired[list[TransitGatewayRouteTableAssociationDict]]
    next_token: NotRequired[str]
