from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_registered_group_members import (
    TransitGatewayMulticastRegisteredGroupMembers,
    TransitGatewayMulticastRegisteredGroupMembersDict,
)


class RegisterTransitGatewayMulticastGroupMembersResult(SdkBaseModel):
    registered_multicast_group_members: Optional[TransitGatewayMulticastRegisteredGroupMembers] = Field(
        default=UNSET, alias="RegisteredMulticastGroupMembers"
    )


class RegisterTransitGatewayMulticastGroupMembersResultDict(TypedDict):
    registered_multicast_group_members: NotRequired[TransitGatewayMulticastRegisteredGroupMembersDict]
