from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_option import RuleOption, RuleOptionDict


class RuleGroupRuleOptionsPair(SdkBaseModel):
    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The ARN of the rule group."""

    rule_options: Optional[list[RuleOption]] = Field(default=UNSET, alias="RuleOptions")
    """The rule options."""


class RuleGroupRuleOptionsPairDict(TypedDict):
    rule_group_arn: NotRequired[str]
    rule_options: NotRequired[list[RuleOptionDict]]
