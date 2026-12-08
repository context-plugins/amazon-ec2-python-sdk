from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface import NetworkInterface, NetworkInterfaceDict


class DescribeNetworkInterfacesResult(SdkBaseModel):
    network_interfaces: Optional[list[NetworkInterface]] = Field(default=UNSET, alias="NetworkInterfaces")
    """Information about the network interfaces."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeNetworkInterfacesResultDict(TypedDict):
    network_interfaces: NotRequired[list[NetworkInterfaceDict]]
    next_token: NotRequired[str]
