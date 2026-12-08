from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionReplaceTransitGatewayRouteRequest(SdkBaseModel):
    action: Literal["ReplaceTransitGatewayRoute"] = Field(default="ReplaceTransitGatewayRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The CIDR range used for the destination match. Routing decisions are based on the most specific match."""

    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the route table."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    blackhole: Optional[bool] = Field(default=UNSET, alias="Blackhole")
    """Indicates whether traffic matching this route is to be dropped."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionReplaceTransitGatewayRouteRequestDict(TypedDict):
    action: Literal["ReplaceTransitGatewayRoute"]
    version: Literal["2016-11-15"]
    destination_cidr_block: str
    transit_gateway_route_table_id: str
    transit_gateway_attachment_id: NotRequired[str]
    blackhole: NotRequired[bool]
    dry_run: NotRequired[bool]
