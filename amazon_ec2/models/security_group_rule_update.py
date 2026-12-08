from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_rule_request import SecurityGroupRuleRequest, SecurityGroupRuleRequestDict


class SecurityGroupRuleUpdate(SdkBaseModel):
    security_group_rule_id: str = Field(alias="SecurityGroupRuleId")
    """The ID of the security group rule."""

    security_group_rule: Optional[SecurityGroupRuleRequest] = Field(default=UNSET, alias="SecurityGroupRule")


class SecurityGroupRuleUpdateDict(TypedDict):
    security_group_rule_id: str
    security_group_rule: NotRequired[SecurityGroupRuleRequestDict]
