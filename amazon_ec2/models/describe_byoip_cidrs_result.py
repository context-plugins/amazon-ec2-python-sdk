from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byoip_cidr import ByoipCidr, ByoipCidrDict


class DescribeByoipCidrsResult(SdkBaseModel):
    byoip_cidrs: Optional[list[ByoipCidr]] = Field(default=UNSET, alias="ByoipCidrs")
    """Information about your address ranges."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeByoipCidrsResultDict(TypedDict):
    byoip_cidrs: NotRequired[list[ByoipCidrDict]]
    next_token: NotRequired[str]
