from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_group import VerifiedAccessGroup, VerifiedAccessGroupDict


class DescribeVerifiedAccessGroupsResult(SdkBaseModel):
    verified_access_groups: Optional[list[VerifiedAccessGroup]] = Field(default=UNSET, alias="VerifiedAccessGroups")
    """Details about the Verified Access groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVerifiedAccessGroupsResultDict(TypedDict):
    verified_access_groups: NotRequired[list[VerifiedAccessGroupDict]]
    next_token: NotRequired[str]
