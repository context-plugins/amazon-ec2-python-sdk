from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_concentrator import VpnConcentrator, VpnConcentratorDict


class DescribeVpnConcentratorsResult(SdkBaseModel):
    vpn_concentrators: Optional[list[VpnConcentrator]] = Field(default=UNSET, alias="VpnConcentrators")
    """Information about the VPN concentrators."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVpnConcentratorsResultDict(TypedDict):
    vpn_concentrators: NotRequired[list[VpnConcentratorDict]]
    next_token: NotRequired[str]
