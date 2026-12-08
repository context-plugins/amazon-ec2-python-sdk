from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_virtual_interface_group import (
    LocalGatewayVirtualInterfaceGroup,
    LocalGatewayVirtualInterfaceGroupDict,
)


class CreateLocalGatewayVirtualInterfaceGroupResult(SdkBaseModel):
    local_gateway_virtual_interface_group: Optional[LocalGatewayVirtualInterfaceGroup] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroup"
    )


class CreateLocalGatewayVirtualInterfaceGroupResultDict(TypedDict):
    local_gateway_virtual_interface_group: NotRequired[LocalGatewayVirtualInterfaceGroupDict]
