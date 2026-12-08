from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_transit_gateway_peering_attachment_request_options import (
    CreateTransitGatewayPeeringAttachmentRequestOptions,
    CreateTransitGatewayPeeringAttachmentRequestOptionsDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTransitGatewayPeeringAttachmentRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayPeeringAttachment"] = Field(
        default="CreateTransitGatewayPeeringAttachment", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway."""

    peer_transit_gateway_id: str = Field(alias="PeerTransitGatewayId")
    """The ID of the peer transit gateway with which to create the peering attachment."""

    peer_account_id: str = Field(alias="PeerAccountId")
    """The ID of the Amazon Web Services account that owns the peer transit gateway."""

    peer_region: str = Field(alias="PeerRegion")
    """The Region where the peer transit gateway is located."""

    options: Optional[CreateTransitGatewayPeeringAttachmentRequestOptions] = Field(default=UNSET, alias="Options")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the transit gateway peering attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayPeeringAttachmentRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayPeeringAttachment"]
    version: Literal["2016-11-15"]
    transit_gateway_id: str
    peer_transit_gateway_id: str
    peer_account_id: str
    peer_region: str
    options: NotRequired[CreateTransitGatewayPeeringAttachmentRequestOptionsDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
