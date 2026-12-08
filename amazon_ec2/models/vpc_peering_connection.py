from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .vpc_peering_connection_state_reason import VpcPeeringConnectionStateReason, VpcPeeringConnectionStateReasonDict
from .vpc_peering_connection_vpc_info import VpcPeeringConnectionVpcInfo, VpcPeeringConnectionVpcInfoDict


class VpcPeeringConnection(SdkBaseModel):
    accepter_vpc_info: Optional[VpcPeeringConnectionVpcInfo] = Field(default=UNSET, alias="AccepterVpcInfo")
    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The time that an unaccepted VPC peering connection will expire."""

    requester_vpc_info: Optional[VpcPeeringConnectionVpcInfo] = Field(default=UNSET, alias="RequesterVpcInfo")
    status: Optional[VpcPeeringConnectionStateReason] = Field(default=UNSET, alias="Status")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the resource."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection."""


class VpcPeeringConnectionDict(TypedDict):
    accepter_vpc_info: NotRequired[VpcPeeringConnectionVpcInfoDict]
    expiration_time: NotRequired[RFC3339DateTime]
    requester_vpc_info: NotRequired[VpcPeeringConnectionVpcInfoDict]
    status: NotRequired[VpcPeeringConnectionStateReasonDict]
    tags: NotRequired[list[TagModelDict]]
    vpc_peering_connection_id: NotRequired[str]
