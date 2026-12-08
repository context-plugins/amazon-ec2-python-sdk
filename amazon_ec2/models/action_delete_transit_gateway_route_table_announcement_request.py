from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayRouteTableAnnouncementRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayRouteTableAnnouncement"] = Field(
        default="DeleteTransitGatewayRouteTableAnnouncement", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_announcement_id: str = Field(alias="TransitGatewayRouteTableAnnouncementId")
    """The transit gateway route table ID that's being deleted."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayRouteTableAnnouncementRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayRouteTableAnnouncement"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_announcement_id: str
    dry_run: NotRequired[bool]
