from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_domain_associations import (
    TransitGatewayMulticastDomainAssociations,
    TransitGatewayMulticastDomainAssociationsDict,
)


class RejectTransitGatewayMulticastDomainAssociationsResult(SdkBaseModel):
    associations: Optional[TransitGatewayMulticastDomainAssociations] = Field(default=UNSET, alias="Associations")


class RejectTransitGatewayMulticastDomainAssociationsResultDict(TypedDict):
    associations: NotRequired[TransitGatewayMulticastDomainAssociationsDict]
