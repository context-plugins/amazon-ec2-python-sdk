from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet import Subnet, SubnetDict


class DescribeSubnetsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    subnets: Optional[list[Subnet]] = Field(default=UNSET, alias="Subnets")
    """Information about the subnets."""


class DescribeSubnetsResultDict(TypedDict):
    next_token: NotRequired[str]
    subnets: NotRequired[list[SubnetDict]]
