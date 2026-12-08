from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict
from .tag_specification import TagSpecification, TagSpecificationDict


class AuthorizeSecurityGroupEgressRequest(SdkBaseModel):
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags applied to the security group rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_id: str = Field(alias="GroupId")
    """The ID of the security group."""

    source_security_group_name: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupName")
    """Not supported. Use IP permissions instead."""

    source_security_group_owner_id: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupOwnerId")
    """Not supported. Use IP permissions instead."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """Not supported. Use IP permissions instead."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """Not supported. Use IP permissions instead."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """Not supported. Use IP permissions instead."""

    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """Not supported. Use IP permissions instead."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The permissions for the security group rules."""


class AuthorizeSecurityGroupEgressRequestDict(TypedDict):
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    group_id: str
    source_security_group_name: NotRequired[str]
    source_security_group_owner_id: NotRequired[str]
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    cidr_ip: NotRequired[str]
    ip_permissions: NotRequired[list[IpPermissionDict]]
