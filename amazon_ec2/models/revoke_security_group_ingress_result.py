from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict
from .revoked_security_group_rule import RevokedSecurityGroupRule, RevokedSecurityGroupRuleDict


class RevokeSecurityGroupIngressResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, returns an error."""

    unknown_ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="UnknownIpPermissions")
    """The inbound rules that were unknown to the service. In some cases, unknownIpPermissionSet might be in a different
    format from the request parameter."""

    revoked_security_group_rules: Optional[list[RevokedSecurityGroupRule]] = Field(
        default=UNSET, alias="RevokedSecurityGroupRules"
    )
    """Details about the revoked security group rules."""


class RevokeSecurityGroupIngressResultDict(TypedDict):
    return_: NotRequired[bool]
    unknown_ip_permissions: NotRequired[list[IpPermissionDict]]
    revoked_security_group_rules: NotRequired[list[RevokedSecurityGroupRuleDict]]
