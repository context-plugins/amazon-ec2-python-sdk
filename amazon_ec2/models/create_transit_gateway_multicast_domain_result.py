from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_domain import TransitGatewayMulticastDomain, TransitGatewayMulticastDomainDict


class CreateTransitGatewayMulticastDomainResult(SdkBaseModel):
    transit_gateway_multicast_domain: Optional[TransitGatewayMulticastDomain] = Field(
        default=UNSET, alias="TransitGatewayMulticastDomain"
    )


class CreateTransitGatewayMulticastDomainResultDict(TypedDict):
    transit_gateway_multicast_domain: NotRequired[TransitGatewayMulticastDomainDict]
