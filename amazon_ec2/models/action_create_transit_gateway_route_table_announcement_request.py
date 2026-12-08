from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTransitGatewayRouteTableAnnouncementRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayRouteTableAnnouncement"] = Field(
        default="CreateTransitGatewayRouteTableAnnouncement", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    peering_attachment_id: str = Field(alias="PeeringAttachmentId")
    """The ID of the peering attachment."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags specifications applied to the transit gateway route table announcement."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayRouteTableAnnouncementRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayRouteTableAnnouncement"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    peering_attachment_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
