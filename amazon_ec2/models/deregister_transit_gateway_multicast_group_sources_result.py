from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_deregistered_group_sources import (
    TransitGatewayMulticastDeregisteredGroupSources,
    TransitGatewayMulticastDeregisteredGroupSourcesDict,
)


class DeregisterTransitGatewayMulticastGroupSourcesResult(SdkBaseModel):
    deregistered_multicast_group_sources: Optional[TransitGatewayMulticastDeregisteredGroupSources] = Field(
        default=UNSET, alias="DeregisteredMulticastGroupSources"
    )


class DeregisterTransitGatewayMulticastGroupSourcesResultDict(TypedDict):
    deregistered_multicast_group_sources: NotRequired[TransitGatewayMulticastDeregisteredGroupSourcesDict]
