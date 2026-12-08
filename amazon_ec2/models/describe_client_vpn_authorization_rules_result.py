from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization_rule import AuthorizationRule, AuthorizationRuleDict


class DescribeClientVpnAuthorizationRulesResult(SdkBaseModel):
    authorization_rules: Optional[list[AuthorizationRule]] = Field(default=UNSET, alias="AuthorizationRules")
    """Information about the authorization rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeClientVpnAuthorizationRulesResultDict(TypedDict):
    authorization_rules: NotRequired[list[AuthorizationRuleDict]]
    next_token: NotRequired[str]
