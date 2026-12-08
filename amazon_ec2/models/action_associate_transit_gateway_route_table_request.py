from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateTransitGatewayRouteTableRequest(SdkBaseModel):
    action: Literal["AssociateTransitGatewayRouteTable"] = Field(
        default="AssociateTransitGatewayRouteTable", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateTransitGatewayRouteTableRequestDict(TypedDict):
    action: Literal["AssociateTransitGatewayRouteTable"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    transit_gateway_attachment_id: str
    dry_run: NotRequired[bool]
