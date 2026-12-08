from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_transit_gateway_attachment_propagation import StateTransitGatewayAttachmentPropagationOrStr


class TransitGatewayAttachmentPropagation(SdkBaseModel):
    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the propagation route table."""

    state: Optional[StateTransitGatewayAttachmentPropagationOrStr] = Field(default=UNSET, alias="State")
    """The state of the propagation route table."""


class TransitGatewayAttachmentPropagationDict(TypedDict):
    transit_gateway_route_table_id: NotRequired[str]
    state: NotRequired[StateTransitGatewayAttachmentPropagationOrStr]
