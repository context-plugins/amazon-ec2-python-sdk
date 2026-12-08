from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_virtual_interface import LocalGatewayVirtualInterface, LocalGatewayVirtualInterfaceDict


class DescribeLocalGatewayVirtualInterfacesResult(SdkBaseModel):
    local_gateway_virtual_interfaces: Optional[list[LocalGatewayVirtualInterface]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaces"
    )
    """Information about the virtual interfaces."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewayVirtualInterfacesResultDict(TypedDict):
    local_gateway_virtual_interfaces: NotRequired[list[LocalGatewayVirtualInterfaceDict]]
    next_token: NotRequired[str]
