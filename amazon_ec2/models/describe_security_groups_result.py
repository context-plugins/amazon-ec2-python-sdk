from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group import SecurityGroup, SecurityGroupDict


class DescribeSecurityGroupsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    security_groups: Optional[list[SecurityGroup]] = Field(default=UNSET, alias="SecurityGroups")
    """Information about the security groups."""


class DescribeSecurityGroupsResultDict(TypedDict):
    next_token: NotRequired[str]
    security_groups: NotRequired[list[SecurityGroupDict]]
