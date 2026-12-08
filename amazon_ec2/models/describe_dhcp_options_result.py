from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dhcp_options import DhcpOptions, DhcpOptionsDict


class DescribeDhcpOptionsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    dhcp_options: Optional[list[DhcpOptions]] = Field(default=UNSET, alias="DhcpOptions")
    """Information about the DHCP options sets."""


class DescribeDhcpOptionsResultDict(TypedDict):
    next_token: NotRequired[str]
    dhcp_options: NotRequired[list[DhcpOptionsDict]]
