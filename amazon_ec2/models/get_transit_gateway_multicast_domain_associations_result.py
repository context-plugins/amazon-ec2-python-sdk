from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_domain_association import (
    TransitGatewayMulticastDomainAssociation,
    TransitGatewayMulticastDomainAssociationDict,
)


class GetTransitGatewayMulticastDomainAssociationsResult(SdkBaseModel):
    multicast_domain_associations: Optional[list[TransitGatewayMulticastDomainAssociation]] = Field(
        default=UNSET, alias="MulticastDomainAssociations"
    )
    """Information about the multicast domain associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayMulticastDomainAssociationsResultDict(TypedDict):
    multicast_domain_associations: NotRequired[list[TransitGatewayMulticastDomainAssociationDict]]
    next_token: NotRequired[str]
