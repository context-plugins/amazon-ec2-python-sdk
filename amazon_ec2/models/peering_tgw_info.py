from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PeeringTgwInfo(SdkBaseModel):
    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network where the transit gateway peer is located."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region of the transit gateway."""


class PeeringTgwInfoDict(TypedDict):
    transit_gateway_id: NotRequired[str]
    core_network_id: NotRequired[str]
    owner_id: NotRequired[str]
    region: NotRequired[str]
