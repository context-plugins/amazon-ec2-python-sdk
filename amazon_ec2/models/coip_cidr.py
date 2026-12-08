from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoipCidr(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """An address range in a customer-owned IP address space."""

    coip_pool_id: Optional[str] = Field(default=UNSET, alias="CoipPoolId")
    """The ID of the address pool."""

    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""


class CoipCidrDict(TypedDict):
    cidr: NotRequired[str]
    coip_pool_id: NotRequired[str]
    local_gateway_route_table_id: NotRequired[str]
