from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReferencedSecurityGroup(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    peering_status: Optional[str] = Field(default=UNSET, alias="PeeringStatus")
    """The status of a VPC peering connection, if applicable."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The Amazon Web Services account ID."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection (if applicable)."""


class ReferencedSecurityGroupDict(TypedDict):
    group_id: NotRequired[str]
    peering_status: NotRequired[str]
    user_id: NotRequired[str]
    vpc_id: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
