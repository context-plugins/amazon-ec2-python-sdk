from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_registered_group_sources import (
    TransitGatewayMulticastRegisteredGroupSources,
    TransitGatewayMulticastRegisteredGroupSourcesDict,
)


class RegisterTransitGatewayMulticastGroupSourcesResult(SdkBaseModel):
    registered_multicast_group_sources: Optional[TransitGatewayMulticastRegisteredGroupSources] = Field(
        default=UNSET, alias="RegisteredMulticastGroupSources"
    )


class RegisterTransitGatewayMulticastGroupSourcesResultDict(TypedDict):
    registered_multicast_group_sources: NotRequired[TransitGatewayMulticastRegisteredGroupSourcesDict]
