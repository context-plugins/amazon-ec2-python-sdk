from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict
from .tag_model import TagModel, TagModelDict


class SecurityGroup(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    ip_permissions_egress: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissionsEgress")
    """The outbound rules associated with the security group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the security group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the security group."""

    security_group_arn: Optional[str] = Field(default=UNSET, alias="SecurityGroupArn")
    """The ARN of the security group."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the security group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the security group."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The inbound rules associated with the security group."""


class SecurityGroupDict(TypedDict):
    group_id: NotRequired[str]
    ip_permissions_egress: NotRequired[list[IpPermissionDict]]
    tags: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
    security_group_arn: NotRequired[str]
    owner_id: NotRequired[str]
    group_name: NotRequired[str]
    description: NotRequired[str]
    ip_permissions: NotRequired[list[IpPermissionDict]]
