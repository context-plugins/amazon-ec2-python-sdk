from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_rule import SecurityGroupRule, SecurityGroupRuleDict


class AuthorizeSecurityGroupIngressResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, returns an error."""

    security_group_rules: Optional[list[SecurityGroupRule]] = Field(default=UNSET, alias="SecurityGroupRules")
    """Information about the inbound (ingress) security group rules that were added."""


class AuthorizeSecurityGroupIngressResultDict(TypedDict):
    return_: NotRequired[bool]
    security_group_rules: NotRequired[list[SecurityGroupRuleDict]]
