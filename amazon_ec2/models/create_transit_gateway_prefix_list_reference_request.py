from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTransitGatewayPrefixListReferenceRequest(SdkBaseModel):
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the prefix list that is used for destination matches."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment to which traffic is routed."""

    blackhole: Optional[bool] = Field(default=UNSET, alias="Blackhole")
    """Indicates whether to drop traffic that matches this route."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateTransitGatewayPrefixListReferenceRequestDict(TypedDict):
    transit_gateway_route_table_id: str
    prefix_list_id: str
    transit_gateway_attachment_id: NotRequired[str]
    blackhole: NotRequired[bool]
    dry_run: NotRequired[bool]
