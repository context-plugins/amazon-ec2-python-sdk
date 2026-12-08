from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_virtual_interface import LocalGatewayVirtualInterface, LocalGatewayVirtualInterfaceDict


class CreateLocalGatewayVirtualInterfaceResult(SdkBaseModel):
    local_gateway_virtual_interface: Optional[LocalGatewayVirtualInterface] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterface"
    )


class CreateLocalGatewayVirtualInterfaceResultDict(TypedDict):
    local_gateway_virtual_interface: NotRequired[LocalGatewayVirtualInterfaceDict]
