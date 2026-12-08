from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdGroupPair(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the security group rule that references this user ID group pair. Constraints: Up to 255
    characters in length. Allowed characters are a-z, A-Z, 0-9, spaces, and ._-:/()#,@[]+=;{}!$*"""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The ID of an Amazon Web Services account. For a referenced security group in another VPC, the account ID of the
    referenced security group is returned in the response. If the referenced security group is deleted, this value is
    not returned."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """[Default VPC] The name of the security group. For a security group in a nondefault VPC, use the security group
    ID. For a referenced security group in another VPC, this value is not returned if the referenced security group is
    deleted."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the referenced security group, if applicable."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection, if applicable."""

    peering_status: Optional[str] = Field(default=UNSET, alias="PeeringStatus")
    """The status of a VPC peering connection, if applicable."""


class UserIdGroupPairDict(TypedDict):
    description: NotRequired[str]
    user_id: NotRequired[str]
    group_name: NotRequired[str]
    group_id: NotRequired[str]
    vpc_id: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
    peering_status: NotRequired[str]
