from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleGroupTypePair(SdkBaseModel):
    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The ARN of the rule group."""

    rule_group_type: Optional[str] = Field(default=UNSET, alias="RuleGroupType")
    """The rule group type. The possible values are Domain List and Suricata."""


class RuleGroupTypePairDict(TypedDict):
    rule_group_arn: NotRequired[str]
    rule_group_type: NotRequired[str]
