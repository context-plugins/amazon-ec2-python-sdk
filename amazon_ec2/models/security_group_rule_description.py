from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupRuleDescription(SdkBaseModel):
    security_group_rule_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupRuleId")
    """The ID of the security group rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security group rule."""


class SecurityGroupRuleDescriptionDict(TypedDict):
    security_group_rule_id: NotRequired[str]
    description: NotRequired[str]
