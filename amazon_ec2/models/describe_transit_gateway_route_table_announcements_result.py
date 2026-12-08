from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_announcement import (
    TransitGatewayRouteTableAnnouncement,
    TransitGatewayRouteTableAnnouncementDict,
)


class DescribeTransitGatewayRouteTableAnnouncementsResult(SdkBaseModel):
    transit_gateway_route_table_announcements: Optional[list[TransitGatewayRouteTableAnnouncement]] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncements"
    )
    """Describes the transit gateway route table announcement."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class DescribeTransitGatewayRouteTableAnnouncementsResultDict(TypedDict):
    transit_gateway_route_table_announcements: NotRequired[list[TransitGatewayRouteTableAnnouncementDict]]
    next_token: NotRequired[str]
