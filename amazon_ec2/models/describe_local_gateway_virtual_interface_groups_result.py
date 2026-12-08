from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_virtual_interface_group import (
    LocalGatewayVirtualInterfaceGroup,
    LocalGatewayVirtualInterfaceGroupDict,
)


class DescribeLocalGatewayVirtualInterfaceGroupsResult(SdkBaseModel):
    local_gateway_virtual_interface_groups: Optional[list[LocalGatewayVirtualInterfaceGroup]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroups"
    )
    """The virtual interface groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewayVirtualInterfaceGroupsResultDict(TypedDict):
    local_gateway_virtual_interface_groups: NotRequired[list[LocalGatewayVirtualInterfaceGroupDict]]
    next_token: NotRequired[str]
