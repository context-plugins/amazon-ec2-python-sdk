from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_rule_update import SecurityGroupRuleUpdate, SecurityGroupRuleUpdateDict


class ActionModifySecurityGroupRulesRequest(SdkBaseModel):
    action: Literal["ModifySecurityGroupRules"] = Field(default="ModifySecurityGroupRules", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_id: str = Field(alias="GroupId")
    """The ID of the security group."""

    security_group_rules: list[SecurityGroupRuleUpdate] = Field(alias="SecurityGroupRules")
    """Information about the security group properties to update."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifySecurityGroupRulesRequestDict(TypedDict):
    action: Literal["ModifySecurityGroupRules"]
    version: Literal["2016-11-15"]
    group_id: str
    security_group_rules: list[SecurityGroupRuleUpdateDict]
    dry_run: NotRequired[bool]
