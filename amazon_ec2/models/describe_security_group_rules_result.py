from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_rule import SecurityGroupRule, SecurityGroupRuleDict


class DescribeSecurityGroupRulesResult(SdkBaseModel):
    security_group_rules: Optional[list[SecurityGroupRule]] = Field(default=UNSET, alias="SecurityGroupRules")
    """Information about security group rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeSecurityGroupRulesResultDict(TypedDict):
    security_group_rules: NotRequired[list[SecurityGroupRuleDict]]
    next_token: NotRequired[str]
