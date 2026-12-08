from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_association import TransitGatewayAssociation, TransitGatewayAssociationDict


class DisassociateTransitGatewayRouteTableResult(SdkBaseModel):
    association: Optional[TransitGatewayAssociation] = Field(default=UNSET, alias="Association")


class DisassociateTransitGatewayRouteTableResultDict(TypedDict):
    association: NotRequired[TransitGatewayAssociationDict]
