from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_deregistered_group_members import (
    TransitGatewayMulticastDeregisteredGroupMembers,
    TransitGatewayMulticastDeregisteredGroupMembersDict,
)


class DeregisterTransitGatewayMulticastGroupMembersResult(SdkBaseModel):
    deregistered_multicast_group_members: Optional[TransitGatewayMulticastDeregisteredGroupMembers] = Field(
        default=UNSET, alias="DeregisteredMulticastGroupMembers"
    )


class DeregisterTransitGatewayMulticastGroupMembersResultDict(TypedDict):
    deregistered_multicast_group_members: NotRequired[TransitGatewayMulticastDeregisteredGroupMembersDict]
