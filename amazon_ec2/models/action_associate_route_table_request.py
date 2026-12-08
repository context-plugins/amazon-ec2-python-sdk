from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateRouteTableRequest(SdkBaseModel):
    action: Literal["AssociateRouteTable"] = Field(default="AssociateRouteTable", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of the internet gateway or virtual private gateway."""

    public_ipv4_pool: Optional[str] = Field(default=UNSET, alias="PublicIpv4Pool")
    """The ID of a public IPv4 pool. A public IPv4 pool is a pool of IPv4 addresses that you've brought to Amazon Web
    Services with BYOIP."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""


class ActionAssociateRouteTableRequestDict(TypedDict):
    action: Literal["AssociateRouteTable"]
    version: Literal["2016-11-15"]
    gateway_id: NotRequired[str]
    public_ipv4_pool: NotRequired[str]
    dry_run: NotRequired[bool]
    subnet_id: NotRequired[str]
    route_table_id: str
