from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict
from .security_group_rule_description import SecurityGroupRuleDescription, SecurityGroupRuleDescriptionDict


class ActionUpdateSecurityGroupRuleDescriptionsIngressRequest(SdkBaseModel):
    action: Literal["UpdateSecurityGroupRuleDescriptionsIngress"] = Field(
        default="UpdateSecurityGroupRuleDescriptionsIngress", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group. You must specify either the security group ID or the security group name in the
    request. For security groups in a nondefault VPC, you must specify the security group ID."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """[Default VPC] The name of the security group. You must specify either the security group ID or the security group
    name. For security groups in a nondefault VPC, you must specify the security group ID."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The IP permissions for the security group rule. You must specify either IP permissions or a description."""

    security_group_rule_descriptions: Optional[list[SecurityGroupRuleDescription]] = Field(
        default=UNSET, alias="SecurityGroupRuleDescriptions"
    )
    """The description for the ingress security group rules. You must specify either a description or IP permissions."""


class ActionUpdateSecurityGroupRuleDescriptionsIngressRequestDict(TypedDict):
    action: Literal["UpdateSecurityGroupRuleDescriptionsIngress"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    group_id: NotRequired[str]
    group_name: NotRequired[str]
    ip_permissions: NotRequired[list[IpPermissionDict]]
    security_group_rule_descriptions: NotRequired[list[SecurityGroupRuleDescriptionDict]]
