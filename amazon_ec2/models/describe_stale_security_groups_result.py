from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stale_security_group import StaleSecurityGroup, StaleSecurityGroupDict


class DescribeStaleSecurityGroupsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    stale_security_group_set: Optional[list[StaleSecurityGroup]] = Field(default=UNSET, alias="StaleSecurityGroupSet")
    """Information about the stale security groups."""


class DescribeStaleSecurityGroupsResultDict(TypedDict):
    next_token: NotRequired[str]
    stale_security_group_set: NotRequired[list[StaleSecurityGroupDict]]
