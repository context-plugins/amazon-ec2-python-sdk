from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dynamic_routing_create_transit_gateway_peering_attachment_request_options import (
    DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptionsOrStr,
)


class CreateTransitGatewayPeeringAttachmentRequestOptions(SdkBaseModel):
    dynamic_routing: Optional[DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptionsOrStr] = Field(
        default=UNSET, alias="DynamicRouting"
    )
    """Indicates whether dynamic routing is enabled or disabled."""


class CreateTransitGatewayPeeringAttachmentRequestOptionsDict(TypedDict):
    dynamic_routing: NotRequired[DynamicRoutingCreateTransitGatewayPeeringAttachmentRequestOptionsOrStr]
