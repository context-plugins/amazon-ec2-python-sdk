from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_security_group_vpc_association import StateSecurityGroupVpcAssociationOrStr


class SecurityGroupVpcAssociation(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The association's security group ID."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The association's VPC ID."""

    vpc_owner_id: Optional[str] = Field(default=UNSET, alias="VpcOwnerId")
    """The Amazon Web Services account ID of the owner of the VPC."""

    state: Optional[StateSecurityGroupVpcAssociationOrStr] = Field(default=UNSET, alias="State")
    """The association's state."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The association's state reason."""

    group_owner_id: Optional[str] = Field(default=UNSET, alias="GroupOwnerId")
    """The Amazon Web Services account ID of the owner of the security group."""


class SecurityGroupVpcAssociationDict(TypedDict):
    group_id: NotRequired[str]
    vpc_id: NotRequired[str]
    vpc_owner_id: NotRequired[str]
    state: NotRequired[StateSecurityGroupVpcAssociationOrStr]
    state_reason: NotRequired[str]
    group_owner_id: NotRequired[str]
