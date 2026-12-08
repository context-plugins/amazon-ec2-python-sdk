from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_subnet import SecondarySubnet, SecondarySubnetDict


class DescribeSecondarySubnetsResult(SdkBaseModel):
    secondary_subnets: Optional[list[SecondarySubnet]] = Field(default=UNSET, alias="SecondarySubnets")
    """Information about the secondary subnets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeSecondarySubnetsResultDict(TypedDict):
    secondary_subnets: NotRequired[list[SecondarySubnetDict]]
    next_token: NotRequired[str]
