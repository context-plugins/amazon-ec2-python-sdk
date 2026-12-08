from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class SecurityGroupForVpc(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The security group's description."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The security group name."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The security group owner ID."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The security group ID."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The security group tags."""

    primary_vpc_id: Optional[str] = Field(default=UNSET, alias="PrimaryVpcId")
    """The VPC ID in which the security group was created."""


class SecurityGroupForVpcDict(TypedDict):
    description: NotRequired[str]
    group_name: NotRequired[str]
    owner_id: NotRequired[str]
    group_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    primary_vpc_id: NotRequired[str]
