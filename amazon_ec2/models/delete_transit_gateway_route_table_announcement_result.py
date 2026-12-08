from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_announcement import (
    TransitGatewayRouteTableAnnouncement,
    TransitGatewayRouteTableAnnouncementDict,
)


class DeleteTransitGatewayRouteTableAnnouncementResult(SdkBaseModel):
    transit_gateway_route_table_announcement: Optional[TransitGatewayRouteTableAnnouncement] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncement"
    )


class DeleteTransitGatewayRouteTableAnnouncementResultDict(TypedDict):
    transit_gateway_route_table_announcement: NotRequired[TransitGatewayRouteTableAnnouncementDict]
