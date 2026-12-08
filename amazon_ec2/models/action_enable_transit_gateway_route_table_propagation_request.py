from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableTransitGatewayRouteTablePropagationRequest(SdkBaseModel):
    action: Literal["EnableTransitGatewayRouteTablePropagation"] = Field(
        default="EnableTransitGatewayRouteTablePropagation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the propagation route table."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    transit_gateway_route_table_announcement_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncementId"
    )
    """The ID of the transit gateway route table announcement."""


class ActionEnableTransitGatewayRouteTablePropagationRequestDict(TypedDict):
    action: Literal["EnableTransitGatewayRouteTablePropagation"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    transit_gateway_attachment_id: NotRequired[str]
    dry_run: NotRequired[bool]
    transit_gateway_route_table_announcement_id: NotRequired[str]
