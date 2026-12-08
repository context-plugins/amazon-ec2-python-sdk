from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stale_ip_permission import StaleIpPermission, StaleIpPermissionDict


class StaleSecurityGroup(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security group."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the security group."""

    stale_ip_permissions: Optional[list[StaleIpPermission]] = Field(default=UNSET, alias="StaleIpPermissions")
    """Information about the stale inbound rules in the security group."""

    stale_ip_permissions_egress: Optional[list[StaleIpPermission]] = Field(
        default=UNSET, alias="StaleIpPermissionsEgress"
    )
    """Information about the stale outbound rules in the security group."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC for the security group."""


class StaleSecurityGroupDict(TypedDict):
    description: NotRequired[str]
    group_id: NotRequired[str]
    group_name: NotRequired[str]
    stale_ip_permissions: NotRequired[list[StaleIpPermissionDict]]
    stale_ip_permissions_egress: NotRequired[list[StaleIpPermissionDict]]
    vpc_id: NotRequired[str]
